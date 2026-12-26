# tt_um_santhoshoff0001_fifo - 8x4 Synchronous FIFO (SKY130)

An 8-deep, 4-bit-wide synchronous FIFO hardened on the SkyWater 130 nm (SKY130) process using the Tiny Tapeout / LibreLane RTL-to-GDS flow.

## Sign-Off Snapshot (CLOCK_PERIOD = 10 ns, 100 MHz)

- **Top module:** `tt_um_santhoshoff0001_fifo` (`1x1` tile)
- **Read latency:** 2 cycles from `rd_en` (`rd_data_q` + `rd_pipe_q`)
- **Worst setup slack (`timing__setup__ws`):** `+3.129 ns` (`max_ss_100C_1v60`)
- **Worst hold slack (`timing__hold__ws`):** `+0.106 ns` (`min_ff_n40C_1v95`)
- **Utilisation:** `22.16%` (`3654.76 um^2` stdcell / `16493.3 um^2` core; `17954.7 um^2` die)
- **Instances:** `4088` total / `505` stdcells / `3583` fill cells (`50` sequential, `152` multi-input comb, `0` setup buffers, `43` hold buffers)
- **GDS artifact (`tt_submission`, 2.12 MB):** https://github.com/santhoshoff0001/tt-sky130/actions/runs/51915147198#artifacts
- **3D layout viewer:** https://santhoshoff0001.github.io/tt-sky130/

## Documentation

- Week 3 timing sweep and pipelining analysis: [docs/week3.md](docs/week3.md)
- Week 4 gate-level sign-off, block diagram, pinout, and layout images: [docs/week4.md](docs/week4.md)

## How to Run Locally

1. Run the cocotb RTL simulation (requires Python, `cocotb`, and Icarus Verilog):
   `cd test && make -B`
2. Inspect final STA, area, and utilisation metrics from a downloaded `GDS_logs` artifact:
   `grep -E "utilization|__area|setup__ws|hold__ws|design__instance__count" runs/wokwi/final/metrics.json`

## Verification

- `gds`, `precheck`, `gl_test`, and `viewer` all passed in Actions run [51915147198](https://github.com/santhoshoff0001/tt-sky130/actions/runs/51915147198).
- Note: GitHub requires signing in to download artifact ZIPs directly, so the public run link above is provided for viewers.
