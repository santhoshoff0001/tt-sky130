# Week 1 — RTL-to-GDSII Progress (`tt-sky130`)

* **Initial RTL Baseline:** Started with a 4-bit bitwise ALU (`tt_um_santhoshoff0001_alu`) and verified RTL/gate-level simulation and LibreLane GDSII generation.
* **Design Update:** Replaced the top module with an `8x4` synchronous FIFO (`tt_um_santhoshoff0001_fifo`, `WIDTH=4`, `DEPTH=8`, `ADDR_W=3`) on a `1x1` tile, mapping `ui_in[3:0]` to data input, `uio_in[0]` to `wr_en`, `uio_in[1]` to `rd_en`, `uo_out[3:0]` to read data, `uo_out[4]` to `empty`, and `uo_out[5]` to `full`.
* **Verification (`test/test.py`):** Checked active-low reset behavior, `empty` and `full` flag assertions, eight sequential writes, and FIFO read ordering.
* **CI & Physical Layout:** Tracked workflow runs and GDSII output using `week1_actions.png` and `gds_render.png`.

![GitHub Actions Workflow Status](week1_actions.png)

![SKY130 GDSII Layout Render](gds_render.png)