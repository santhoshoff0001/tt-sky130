# Week 2: Synthesis, Place and Route (8x4 FIFO)

## Reports & Warnings Summary
| Metric / Check | Value | Notes |
| :--- | :--- | :--- |
| Tile size | `1x1` | Die `161.0 x 111.52`, core `2.76 2.72 158.24 108.8` (`unithd`) |
| Total instances | `580` | `502` stdcells, `0` macros/pad/cover cells |
| Sequential / Comb cells | `46` seq / `162` multi-input comb | Plus `2` buffers and `2` inverters |
| Physical / CTS / Repair cells | `225` tap, `78` fill, `54` timing, `38` hold, `11` clk buf | From `49-checker-disconnectedpins/state_out.json` |
| Utilisation | `15.1% -> 19.2% -> 21.5%` | Floorplan -> CTS -> final checks |
| Precheck / Magic DRC | `PASS` (`COUNT: 0`) | All checks in `precheck_reports/results.md` green |
| `gl_test` | `PASS` (1/1, 0 failures) | From `gatelevel_test_results/results.xml` |

### Warnings Observed
- **ABC multi-output cell warning (`sky130_fd_sc_hd__fa_1`):** Synthesis mapped part of the logic to multi-output cells; normal for counters/pointers.
- **`ODB-0220` / `LEFPARS-2008` (`NOWIREEXTENSIONATPIN`):** Old LEF syntax notice from the PDK/tools; no DRC or LVS impact.
- **`ORD-0039` / flow warning counters:** OpenROAD flow warnings reported in metrics; nothing blocked signoff or precheck.

## Flow Overview
See **ASIC Flow Overview** in `README.md`.

## 3D Layout Inspection
![3D Layout Overview](week2_3d_overview.png)
![Standard Cells, Power Rails, and FIFO Logic](week2_3d_cells.png)

- **Standard cells:** `46` sequential cells and `162` multi-input combinational cells sit inside the `unithd` rows, bringing utilization to `21.5%`.
- **Power rails:** Power and ground stripes feed the rows alongside `225` tap cells and `78` fill cells, passing precheck power checks.
- **FIFO logic:** The registers, pointers, and `full`/`empty` control are buffered with `54` timing-repair buffers, `38` hold buffers, and `11` clock buffers.
