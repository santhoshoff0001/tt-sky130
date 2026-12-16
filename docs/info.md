# Tiny Tapeout SKY130 Project Info

* **Top Module:** `tt_um_santhoshoff0001_fifo`
* **Repository:** `santhoshoff0001/tt-sky130`
* **Tile Size:** `1x1` (SKY130)
* **Core Block:** `8x4` Synchronous FIFO (`WIDTH=4`, `DEPTH=8`, `ADDR_W=3`)

## Pinout & Signal Mapping

* **`clk` / `rst_n`:** Clock and active-low synchronous reset (`!rst_n` resets read/write pointers, count, and output register).
* **`ui_in[3:0]`:** 4-bit write data input (`din`).
* **`uio_in[0]`:** Write enable (`wr_en`).
* **`uio_in[1]`:** Read enable (`rd_en`).
* **`uo_out[3:0]`:** 4-bit registered read data output (`dout`).
* **`uo_out[4]`:** FIFO `empty` status flag (`1` when empty, `0` otherwise).
* **`uo_out[5]`:** FIFO `full` status flag (`1` when full, `0` otherwise).
* **Unused Pins:** Tied safely to `0` to avoid floating or undriven nets.

## Layout & Verification Artifacts

* **GDSII Layout Render:** `gds_render.png`
* **GitHub Actions / Verification Log:** `week1_actions.png`
* **Testbench:** `test/test.py` (`cocotb` verification for reset flags, 8 writes, full/empty transitions, and ordered readout)