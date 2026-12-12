`default_nettype none

module tt_um_santhoshoff0001_alu (
    input  wire [7:0] ui_in,    // Dedicated inputs: [3:0]=A, [7:4]=B
    output wire [7:0] uo_out,   // Dedicated outputs: [3:0]=result, [7:4]=0
    input  wire [7:0] uio_in,   // IOs input path: [7:6]=opcode select
    output wire [7:0] uio_out,  // IOs output path (unused -> 0)
    output wire [7:0] uio_oe,   // IOs enable path (0 = input)
    input  wire       ena,      // always 1 when powered
    input  wire       clk,      // clock
    input  wire       rst_n     // synchronous active-low reset
);

  wire [3:0] a   = ui_in[3:0];
  wire [3:0] b   = ui_in[7:4];
  wire [1:0] sel = uio_in[7:6];

  reg [3:0] result;

  always @(posedge clk) begin
    if (!rst_n) begin
      result <= 4'b0000;
    end else begin
      case (sel)
        2'b00:   result <= a & b;
        2'b01:   result <= a | b;
        2'b10:   result <= a ^ b;
        2'b11:   result <= ~a;
        default: result <= 4'b0000;
      endcase
    end
  end

  assign uo_out  = {4'b0000, result};
  assign uio_out = 8'b0;
  assign uio_oe  = 8'b0;

  wire _unused = &{ena, uio_in[5:0], 1'b0};

endmodule
