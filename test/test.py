# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start 8x4 FIFO test")

    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)
    await Timer(100, unit="ns")

    uo = int(dut.uo_out.value)
    assert (uo >> 4) & 1 == 1, "Expected empty flag high after reset"
    assert (uo >> 5) & 1 == 0, "Expected full flag low after reset"

    # Write 8 values until full
    values = [0x1, 0x3, 0x5, 0x7, 0x9, 0xB, 0xD, 0xF]
    for val in values:
        dut.ui_in.value = val & 0x0F
        dut.uio_in.value = 0b01  # wr_en = 1, rd_en = 0
        await ClockCycles(dut.clk, 1)
        await Timer(100, unit="ns")

    # Stop writing and verify full flag
    dut.uio_in.value = 0b00
    await Timer(10, unit="ns")
    uo = int(dut.uo_out.value)
    assert (uo >> 5) & 1 == 1, "Expected full flag high after 8 writes"
    assert (uo >> 4) & 1 == 0, "Expected empty flag low when full"

    # Read all 8 values back in FIFO order (2-cycle total latency: rd_data_q + rd_pipe_q)
    dut.uio_in.value = 0b10  # wr_en = 0, rd_en = 1
    await ClockCycles(dut.clk, 2)
    await Timer(100, unit="ns")

    for expected in values[:-1]:
        actual = int(dut.uo_out.value) & 0x0F
        assert actual == expected, f"Expected {expected:#x}, got {actual:#x}"
        await ClockCycles(dut.clk, 1)
        await Timer(100, unit="ns")

    # Stop reading and capture the final pipelined output
    dut.uio_in.value = 0b00
    await ClockCycles(dut.clk, 1)
    await Timer(100, unit="ns")
    actual = int(dut.uo_out.value) & 0x0F
    assert actual == values[-1], f"Expected {values[-1]:#x}, got {actual:#x}" 

    dut._log.info("All FIFO tests passed!")
