# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    
    await ClockCycles(dut.clk, 4)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)
    
    dut._log.info("Test project behavior")

    # Set the input values you want to test
    dut.ui_in.value = 0x02
    dut.uio_in.value = 0b00000100

    # Wait for one clock cycle to see the output values
    await ClockCycles(dut.clk, 1)
    dut.uio_in.value =0
    dut.ui_in.value=0

    # The following assersion is just an example of how to check the output values.
    # Change it to match the actual expected output of your module:
    dut.ui_in.value = 0x00
    dut.uio_in.value = 0b00001000
    await ClockCycles(dut.clk, 1)
    
    dut.uio_in.value=0
    await ClockCycles(dut.clk, 1)
    
    #load x_in[7:0] =3
    dut.ui_in.value= 0x03
    dut.uio_in.value= 0b00000001
    await ClockCycles(dut.clk, 1)
    dut.uio_in.value=0
        
    #load x_in[15:8] =0
    dut.ui_in.value= 0x00
    dut.uio_in.value= 0b00000010
    await ClockCycles(dut.clk, 1)
    dut.uio_in.value=0
    
    #neuron step 
    dut.ui_in.value=0
    dut.uio_in.value= 0b00010000
    await ClockCycles(dut.clk, 1)
    
    #debug lines 
    # dut._log.info(f"STEP bw_products= {dut.user_project.neuron_core.bw_products.value.to_signed()}")
    # dut._log.info(f"STEP core_x= {dut.user_project.core_x.value.to_signed()}")
   
    dut.uio_in.value =0
    await ClockCycles(dut.clk, 1)
    result= dut.uo_out.value.to_unsigned()
    
    # dut._log.info(f" w_in ={dut.user_project.neuron_core.w_in.value.to_signed()}")
    # dut._log.info(f" bw_products ={dut.user_project.neuron_core.bw_products.value.to_signed()}")
    # dut._log.info(f" v_mem ={dut.user_project.neuron_core.v_mem.value.to_signed()}")
    
    # dut._log.info(f"sum_pipeline_reg= {dut.user_project.neuron_core.sum_pipeline_reg.value.to_signed()}")
    # dut._log.info(f"STEP core_x= {dut.user_project.neuron_core.neuron_update_en_reg.value}")
    
    
    # dut._log.info(f" neuron_update_en_reg={dut.user_project.neuron_core.neuron_update_en_reg.value}")
    # dut._log.info(f" neuron_update_en_reg={dut.user_project.neuron_core.v_next.value.to_signed()}")
    
    await ClockCycles(dut.clk, 1)
    result= dut.uo_out.value.to_unsigned()
    
    # dut._log.info(f"Neuron:0x {result:02x}")
    
    assert (result & 0x0F) == 6, \
        f"Expected spike_out to be 6, but got {result & 0x0F}"
    
    assert ((result >> 4) &1)== 0, \
        f"Neuron shouldn't spike"
    
    # Keep testing the module by changing the input values, waiting for
    # one or more clock cycles, and asserting the expected output values.
