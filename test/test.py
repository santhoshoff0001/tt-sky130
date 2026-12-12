# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


def pack_inputs(a: int, b: int, sel: int) -> tuple[int, int]:
    """Pack 4-bit A, 4-bit B, and 2-bit sel (on uio_in[7:6])."""
    ui_val = ((b & 0x0F) << 4) | (a & 0x0F)
    uio_val = (sel & 0x03) << 6
    return ui_val, uio_val


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start ALU test")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)
    await Timer(100, unit="ns")

    # Verify reset cleared result to 0
    assert (int(dut.uo_out.value) & 0x0F) == 0

    test_cases = [
        (0xA, 0xC, 0b00, 0xA & 0xC),          # AND
        (0xA, 0xC, 0b01, 0xA | 0xC),          # OR
        (0xA, 0xC, 0b10, 0xA ^ 0xC),          # XOR
        (0x5, 0x0, 0b11, (~0x5) & 0x0F),      # NOT A (4-bit)
        (0x3, 0x9, 0b00, 0x3 & 0x9),
        (0x3, 0x9, 0b01, 0x3 | 0x9),
        (0x3, 0x9, 0b10, 0x3 ^ 0x9),
        (0xF, 0x0, 0b11, (~0xF) & 0x0F),
    ]

    for a, b, sel, expected in test_cases:
        ui_val, uio_val = pack_inputs(a, b, sel)
        dut.ui_in.value = ui_val
        dut.uio_in.value = uio_val

        # Wait for the rising clock edge plus 100 ns for gate-level delays to settle
        await ClockCycles(dut.clk, 1)
        await Timer(100, unit="ns")

        actual = int(dut.uo_out.value) & 0x0F
        assert actual == expected, (
            f"Mismatch for A={a:#x}, B={b:#x}, sel={sel:02b}: "
            f"got {actual:#x}, expected {expected:#x}"
        )

    dut._log.info("All ALU tests passed!")
