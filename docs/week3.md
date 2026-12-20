# Week 3: Timing Analysis, Clock Sweep & Pipelining

## Overview
This week focuses on static timing analysis (STA) and clock-period sweep testing for `tt_um_santhoshoff0001_fifo` (8x4 FIFO) on SkyWater SKY130 via LibreLane in GitHub Actions. After mapping setup/hold slack across `20 ns`, `10 ns`, `5 ns`, and `3 ns`, a 1-cycle output pipeline stage (`rd_pipe_q`) was added in `src/project.v` and `test/test.py` was updated for the extra read latency.

## Clock Period Sweep
| `CLOCK_PERIOD` (ns) | Freq (MHz) | State | Worst Setup Slack (`setup__ws`) | Worst Hold Slack (`hold__ws`) | Total Instances | Stdcells | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `20` | `50` | Pre-pipe baseline | `+10.533 ns` | `+0.117 ns` | `4120` | `502` | Pass |
| `10` | `100` | Pre-pipe | `+2.533 ns` | `+0.117 ns` | `4120` | `502` | Pass |
| `10` | `100` | Pipelined (`GDS_logs(7)`) | `+3.129 ns` | `+0.106 ns` | `4088` | `505` | Pass |
| `5` | `200` | Pre-pipe | `-0.226 ns` | `+0.116 ns` | `4119` | `502` | Fail |
| `5` | `200` | Pipelined (`GDS_logs(6)`) | `-0.309 ns` | `+0.112 ns` | `4086` | `505` | Fail |
| `3` | `333` | Pre-pipe (`GDS_logs(4)`) | `-1.567 ns` | `+0.103 ns` | `4053` | `507` | Fail |
| `3` | `333` | Pipelined (`GDS_logs(5)`) | `-1.459 ns` | `+0.105 ns` | `4056` | `515` | Fail |

## Critical Path Analysis (`max_ss_100C_1v60`)
From `55-openroad-stapostpnr/max_ss_100C_1v60/sta.log`:
- **Path:** `_325_/Q` (`r_ptr_q[0]`) -> `fanout10` (`sky130_fd_sc_hd__dlymetal6s2s_1`, slew ~`0.971 ns`) -> 5-stage combinational cone (`_258_` `mux2_1` -> `_259_` `and2b_2` -> `_263_` `o22a_2` -> `_264_` `mux2_1` -> `_265_` `and2_2`) -> `_332_/D`.
- **Secondary violators:** Synchronous reset paths such as `rst_n -> _310_/D` also appeared near the top of the setup violator list.
- **Hold margins:** Stayed positive across all tested periods and corners (`+0.103 ns` to `+0.117 ns` worst hold slack).

## Optimization & Before/After Comparison (`3 ns`)
To break the read output path, `rd_pipe_q` was registered on `posedge clk` (`uo_out[3:0] = rd_pipe_q`). Because total read-data latency increased to 2 cycles from `rd_en` assertion, `test/test.py` was updated with a 2-cycle prime (resolving an initial `Expected 0x1, got 0x0` mismatch on commit `8305608`).

| Metric | Before (`GDS_logs(4)`) | After (`GDS_logs(5)`) | Delta |
| :--- | :--- | :--- | :--- |
| Worst Setup Slack (`timing__setup__ws`) | `-1.567 ns` | `-1.459 ns` | `+0.108 ns` |
| Worst Hold Slack (`timing__hold__ws`) | `+0.103 ns` | `+0.105 ns` | `+0.002 ns` |
| Total Instances | `4053` | `4056` | `+3` |
| Stdcells | `507` | `515` | `+8` |
| Sequential Cells | `46` | `50` | `+4` |
| Multi-Input Comb. Cells | `162` | `152` | `-10` |
| Timing Repair Buffers | `59` | `69` | `+10` |
| Clock Buffers | `11` | `15` | `+4` |
| Setup Buffers | `19` | `16` | `-3` |
| Hold Buffers | `24` | `37` | `+13` |

## Sign-Off Decision
`CLOCK_PERIOD` is kept at **`10` ns** (100 MHz) in `src/config.json`, where the pipelined design achieves `+3.129 ns` setup slack and `+0.106 ns` hold slack with zero setup buffers required. Both `5 ns` (`-0.309 ns`) and `3 ns` (`-1.459 ns`) remain setup-limited at the slow/hot `max_ss_100C_1v60` corner.
