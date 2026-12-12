# Week 1: 4-Bit Bitwise ALU

## Design Overview
This module (`tt_um_santhoshoff0001_alu`) implements a synchronous 4-bit bitwise ALU with an active-low synchronous reset (`!rst_n`).

## Pinout
- `ui_in[3:0]` (`A0`–`A3`): 4-bit operand A
- `ui_in[7:4]` (`B0`–`B3`): 4-bit operand B
- `uio_in[7:6]` (`SEL0`, `SEL1`): Opcode select (`00` = `A & B`, `01` = `A | B`, `10` = `A ^ B`, `11` = `~A`)
- `uo_out[3:0]` (`RES0`–`RES3`): 4-bit registered result
- `uo_out[7:4]`, `uio_out[7:0]`, `uio_oe[7:0]`: Tied to `0`

## Verification & Results
- `test/test.py` tests reset behavior and all four opcodes (`&`, `|`, `^`, `~`) across multiple input pairs using `cocotb`.
- GitHub Actions `test`, `docs`, and `gds` workflows verified.
