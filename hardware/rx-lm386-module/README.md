# RX variant with the LM386 at real DIP pitch

Same receiver, but the LM386 holes are at real 2.54 mm pitch (7.62 mm between rows) so a DIP-8 socket fits directly. The fine tracks around the LM386 are engraved with a spring-loaded diamond tip; everything else with the V-bit.

Run the G-code in this order:

1. `RX_1_vbit_isolation_LM386_area_excluded_Z-36.8.gcode` (V-bit, skips the LM386 area)
2. `RX_2_diamond_spring_bit_LM386_area_Z-0.30.gcode` (diamond tip, **does not spin**, Z zero on the copper surface)
3. `RX_3_drill_0.6mm_Z-29.1.gcode`

Z values were measured on my machine: check them on yours.
