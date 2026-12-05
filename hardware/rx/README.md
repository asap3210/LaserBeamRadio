# RX: laser receiver

BPW34 photodiode → 2N3904 voltage stage → LM386 → 8 Ω speaker, plus a biased `JADC` output (≈ 1.5 V idle) for an ESP32 or Arduino Nano ADC.

- **Supply:** 5 V USB on header J5 (reference design). The assembled build in `../../docs/assembly/` runs from a 12 V source → 1N5819 → 7809 (9 V).
- **Board:** single-sided, components on the side without copper. See `../v2-compact/rx/` for the 90 × 70 mm compact layout with two wire links.
- `pcb/`: 1:1 templates (PDF/SVG) and toolpath overlay.
- `gcode/`: `1_vbit_isolation` (Z −36.8) then `2_drill_0.6mm` (Z −29.1). **Z values were measured on my machine: check them on yours.**
- Schematic: `../v2-compact/rx/schematic/RX_schematic.svg`.
- Diagnostics: [`../../docs/diagnostics/receiver_diagnostic_guide.md`](../../docs/diagnostics/receiver_diagnostic_guide.md)
- BOM: [`../../bom/BOM_RX.csv`](../../bom/BOM_RX.csv) and [`../../bom/BOM_RX_power_12V_option.csv`](../../bom/BOM_RX_power_12V_option.csv)
