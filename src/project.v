/*
 * Copyright (c) 2024 Your Name
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_amazing_sage_snn (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

reg signed [7:0] x_reg; 

wire core_reset;
assign core_reset = ~rst_n;

wire signed [7:0] core_x; 
assign core_x= uio_in[4] ? x_reg:8'd0;

wire spike_out; 
wire spike_out_1; 

wire signed [7:0] v_mem; 
wire signed [7:0] v_mem_1; 

wire signed [3:0] v_mem_bit; 
wire signed [3:0] v_mem_bit_1;

always @(posedge clk or negedge rst_n) begin
  if (!rst_n) begin
      x_reg <= 8'd0;
  end else begin
      if(uio_in[0]) begin
        x_reg[7:0] <= ui_in; 
      end 

      // if (uio_in[1]) begin
      //   x_reg[15:8] <= ui_in; 
      // end
  end
end

lif_neuron neuron_core(
  .clk(clk),
  .reset(core_reset),

  .x_in(core_x), 

  .spike_out(spike_out), 
  .v_mem(v_mem), 
  .v_mem_bit(v_mem_bit), 

  .spike_out_1(spike_out_1), 
  .v_mem_1(v_mem_1), 
  .v_mem_bit_1(v_mem_bit_1),

  .write_en(uio_in[2]),
  .write_addr(ui_in[7:4]),
  .w_in_data(ui_in[3:0]),

  .read_en(uio_in[3]),
  .read_addr(ui_in[3:0])
);

assign uo_out = uio_in[5] 
                ? {3'b000, spike_out_1, v_mem_bit_1}
                : {3'b000, spike_out, v_mem_bit}; 


assign uio_out =8'b00000000; 
assign uio_oe =8'b00000000; 

wire _unused; 
assign _unused = &{ena, uio_in[7:6],uio_in[1], v_mem, v_mem_1, 1'b0};

endmodule

`default_nettype wire