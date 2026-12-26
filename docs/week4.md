# Week 4: Gate-Level Sign-Off - 8x4 Synchronous FIFO

## Block Diagram

    ui_in[3:0]  -> wr_data [mem 8x4] -> rd_data_q -> rd_pipe_q -> uo_out[3:0] (2-cycle read)
    uio_in[0]   -> wr_en   -> w_ptr_q, count_q
    uio_in[1]   -> rd_en   -> r_ptr_q, count_q
    count_q     -> empty (uo_out[4]), full (uo_out[5])
    clk, rst_n  -> sync active-low reset; uo_out[7:6]=0, uio_out=0, uio_oe=0

## Pinout

- `ui_in[3:0]`: Input (4) - Write data (`wr_data`)
- `uio_in[0]`: Input (1) - Write enable (`wr_en`)
- `uio_in[1]`: Input (1) - Read enable (`rd_en`)
- `uo_out[3:0]`: Output (4) - Pipelined read data (`rd_pipe_q`, 2-cycle latency)
- `uo_out[4]`: Output (1) - FIFO `empty` flag
- `uo_out[5]`: Output (1) - FIFO `full` flag
- `uo_out[7:6]`: Output (2) - Tied to `0`
- `uio_out`, `uio_oe`: Output (8, 8) - Tied to `0` (inputs only)
- `clk`, `rst_n`, `ena`: Input (1, 1, 1) - Clock, sync active-low reset, power enable

## Sign-Off Results (CLOCK_PERIOD = 10 ns, 100 MHz)

- Worst setup slack (`timing__setup__ws`): `+3.129 ns`
- Worst hold slack (`timing__hold__ws`): `+0.106 ns`
- Instances: `4088` total / `505` stdcells (`50` sequential, `152` multi-input comb, `0` setup buffers, `43` hold buffers)
- Utilisation: check `runs/wokwi/final/metrics.json` for exact die/core utilisation
- Verification: `test`, `docs`, and `gds` green on commit `542265f` (add `gl_test`/`precheck` check and GDS artifact URL)

## Layout and Checks

![3D GDS Layout](week4_layout.png)
![GitHub Actions Sign-Off](week4_actions.png)

## What I Would Change Next

- Document or align `empty`/`full` flag timing with the 2-cycle read latency so downstream logic does not mis-sample during back-to-back drains.
- Add cocotb tests for simultaneous read/write, full-overflow, empty-underflow, and multi-wrap stress, then re-verify `gl_test`.
- Revisit the `max_ss_100C_1v60` pointer/reset cone if targeting `5 ns` (200 MHz).
