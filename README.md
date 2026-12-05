# LaserBeamRadio

Audio over a laser beam: a transmitter modulates the current of a red laser module with an audio signal, and a photodiode receiver turns it back into sound.

> Hobby project. Range figures in the documents are estimates, not measurements.

![TX schematic](hardware/v2-compact/tx/schematic/TX_schematic.png)
![RX schematic](hardware/v2-compact/rx/schematic/RX_schematic.png)

## How it works

- **Transmitter (TX):** an S8050 transistor acts as a current sink for a KY-008 650 nm laser module. Audio enters through a level pot and a coupling capacitor and varies the laser current (max 25 mA).
- **Receiver (RX):** a BPW34 photodiode feeds a 2N3904 stage, then an LM386 drives an 8 Ω speaker. A second branch outputs the signal on a `JADC` header for an ESP32 or Arduino Nano ADC.
- **Firmware:** sketches that read `JADC`; with the Nano, a Python player streams audio to the PC.

## Repository layout

```
hardware/
  tx/                  transmitter: schematic, 1:1 PCB templates, G-code
  rx/                  receiver: PCB templates, G-code
  rx-lm386-module/     receiver variant with LM386 at real DIP pitch
  v2-compact/          compact 5 V boards (tx, rx) with schematics
bom/                   bills of materials (CSV)
firmware/
  nano/                Arduino Nano sketches
  esp32/               ESP32 sketch
  pc/                  Python audio player for the Nano stream
docs/
  assembly/            RX assembly drawings (9 V / 12 V)
  diagnostics/         step-by-step receiver diagnostic guide
  tia-upgrade/         optional transimpedance-amplifier mini board (not built)
media/
  renders/             3D renders of the boards
  video/               demo video
```

## Bills of materials

- [`bom/BOM_TX.csv`](bom/BOM_TX.csv)
- [`bom/BOM_RX.csv`](bom/BOM_RX.csv)
- [`bom/BOM_RX_power_12V_option.csv`](bom/BOM_RX_power_12V_option.csv)
- [`bom/BOM_TIA_upgrade_optional.csv`](bom/BOM_TIA_upgrade_optional.csv)

## Building the boards

Single-sided PCBs milled on a GRBL CNC with a V-bit, components on the side without copper.

1. Print the 1:1 template (PDF) at 100 % and check the 50 mm ruler.
2. Run `1_vbit_isolation` G-code, then `2_drill_0.6mm`.
3. Solder, then follow the [diagnostic guide](docs/diagnostics/receiver_diagnostic_guide.md) before connecting anything else.

**The Z values in the G-code were measured on my machine. Check them on yours before milling.**

## Safety

The KY-008 is a laser module: never aim it at eyes or reflective surfaces. Keep the laser current below 25 mA and start with the current pot at minimum.

## License

Free for anyone to use, modify and share under the [MIT License](LICENSE), as long as you credit the project and link to <https://github.com/asap3210/LaserBeamRadio>. This covers the hardware designs, G-code, BOMs, firmware and docs.
