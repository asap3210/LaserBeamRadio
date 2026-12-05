# TX: laser transmitter

Current-sink modulator: an S8050 drives a KY-008 650 nm laser module. Audio changes the laser current.

- **Supply:** 5 V USB on header J5. **Laser current limit: 25 mA.** Start with VR3 at minimum and raise it while watching a meter in series.
- **Board:** single-sided, 45 × 55 mm, components on the side without copper.
- `schematic/` is the 5 V reference schematic (also in `../v2-compact/tx/schematic/`).
- `pcb/` holds 1:1 templates (PDF/SVG; print at 100 %, check the 50 mm ruler) and a toolpath overlay.
- `gcode/`: `1_vbit_isolation` (V-bit, one pass, Z −36.8) then `2_drill_0.6mm` (Z −29.1). **Z values were measured on my machine: check them on yours.**
- BOM: [`../../bom/BOM_TX.csv`](../../bom/BOM_TX.csv)
