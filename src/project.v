`default_nettype none

module tt_um_santhoshoff0001_fifo #(
    parameter WIDTH = 4,
    parameter DEPTH = 8,
    parameter ADDR_W = 3
) (
    input  wire [7:0] ui_in,    // Dedicated inputs: [3:0] = write data
    output wire [7:0] uo_out,   // Dedicated outputs: [3:0] = read data, [4] = empty, [5] = full
    input  wire [7:0] uio_in,   // IOs input path: [0] = wr_en, [1] = rd_en
    output wire [7:0] uio_out,  // IOs output path (unused -> 0)
    output wire [7:0] uio_oe,   // IOs enable path (0 = input)
    input  wire       ena,      // always 1 when powered
    input  wire       clk,      // clock
    input  wire       rst_n     // synchronous active-low reset
);

  wire [WIDTH-1:0] wr_data = ui_in[3:0];
  wire             wr_en   = uio_in[0];
  wire             rd_en   = uio_in[1];

  reg [WIDTH-1:0] mem [0:DEPTH-1];
  reg [ADDR_W-1:0] w_ptr_q;
  reg [ADDR_W-1:0] r_ptr_q;
  reg [ADDR_W:0]   count_q;
  reg [WIDTH-1:0]  rd_data_q;
  reg [WIDTH-1:0] rd_pipe_q;

  wire empty = (count_q == {(ADDR_W+1){1'b0}});
  wire full  = (count_q == DEPTH[ADDR_W:0]);

  wire do_write = wr_en && !full;
  wire do_read  = rd_en && !empty;

  integer i;

  always @(posedge clk) begin
    if (!rst_n) begin
      w_ptr_q   <= {ADDR_W{1'b0}};
      r_ptr_q   <= {ADDR_W{1'b0}};
      count_q   <= {(ADDR_W+1){1'b0}};
      rd_data_q <= {WIDTH{1'b0}};
      rd_pipe_q <= {WIDTH{1'b0}};
      for (i = 0; i < DEPTH; i = i + 1) begin
        mem[i] <= {WIDTH{1'b0}};
      end
    end
    else begin
      rd_pipe_q <= rd_data_q;
      if (do_write) begin
        mem[w_ptr_q] <= wr_data;
        w_ptr_q      <= w_ptr_q + {{(ADDR_W-1){1'b0}}, 1'b1};
      end

      if (do_read) begin
        rd_data_q <= mem[r_ptr_q];
        r_ptr_q   <= r_ptr_q + {{(ADDR_W-1){1'b0}}, 1'b1};
      end

      case ({do_write, do_read})
        2'b10:   count_q <= count_q + {{ADDR_W{1'b0}}, 1'b1};
        2'b01:   count_q <= count_q - {{ADDR_W{1'b0}}, 1'b1};
        default: count_q <= count_q; // simultaneous read+write or neither
      endcase
    end
  end

  assign uo_out[3:0]   = rd_pipe_q;
  assign uo_out[4]     = empty;
  assign uo_out[5]     = full;
  assign uo_out[7:6]   = 2'b00;

  assign uio_out = 8'b0;
  assign uio_oe  = 8'b0;
  
  wire _unused = &{ena, ui_in[7:4], uio_in[7:2], 1'b0};

endmodule
