## How it works

`tt_um_santhoshoff0001_alu` is a synchronous 4-bit bitwise ALU with an active-low reset (`rst_n`). On every rising edge of `clk`, it samples two 4-bit operands (`A` on `ui_in[3:0]` and `B` on `ui_in[7:4]`) and a 2-bit opcode (`sel` on `uio_in[7:6]`), then updates the 4-bit registered output on `uo_out[3:0]`:

- `00`: Bitwise AND (`A & B`)
- `01`: Bitwise OR (`A | B`)
- `10`: Bitwise XOR (`A ^ B`)
- `11`: Bitwise NOT (`~A`)

Unused output pins (`uo_out[7:4]`, `uio_out[7:0]`, and `uio_oe[7:0]`) are tied to `0`.

## How to test

Run the `cocotb` testbench in `test/test.py` (`make` inside `test/` or via the GitHub Actions `test` workflow). The test resets the module with `rst_n = 0`, releases reset (`rst_n = 1`), drives packed `(A, B, sel)` test vectors on `ui_in` and `uio_in[7:6]`, waits one clock cycle per vector, and verifies `uo_out[3:0]` against expected results for all four operations.

## External hardware

None required.
