# Laser receiver: step-by-step diagnostic guide

## Before you start

Follow the phases in order and fix one fault at a time; after each fix, repeat the phase where it showed up. Phases A to C are done with the board **unpowered**.

**You need:** multimeter with continuity beep, current-limited supply, magnifier, desoldering braid, a hobby knife and the printed board template.

**Rules**

1. Write every measurement in the log sheet at the end.
2. First power-up at 5.0 V with a **30 mA limit**, with no photodiode, no speaker and no ESP32 connected.
3. For voltages, the black probe always goes to ground (GND pin of J5).
4. A resistor measured **while soldered in the board** reads low: there are parallel paths and Q2's base-emitter junction conducts at low voltage. Lift one leg for the real value.
5. If anything gets hot or the current exceeds 15 mA, power off and go back to Phase B.

**Component values**

| Component | Value | Function |
|---|---|---|
| Rb1 | 47 kΩ | +5 V to Q2 base |
| Rb2 | 20 kΩ | Q2 base to ground |
| Re2 | 1 kΩ | Q2 emitter to ground |
| Rc | 2 kΩ | +5 V to Q2 collector |
| Ra1 / Ra2 | 22 kΩ / 10 kΩ | divider that sets ADCN |
| Rpd | 22 kΩ | photodiode anode to ground |
| Rs | 1 kΩ | ADCN to ADC output |
| R4 | 10 Ω | ZB2 to ground |
| Cin, Cd2 | 100 nF | input coupling and decoupling |
| C8 | 47 nF | output to ZB2 |
| Ce, Co, Ca, C5, C6, C7 | 10 µF electrolytic | see Phase C |
| C9 | 220 µF electrolytic | output to speaker |
| Q2 | 2N3904 | input amplifier |
| IC2 | LM386 | audio amplifier |

## Phase A: visual inspection (unpowered)

Goal: spot the most common faults by eye before measuring. Use a magnifier and good light, on both sides of the board.

- [ ] **Solder bridges on the LM386:** check every pair of neighbouring pins, especially pin 1 to pin 2 and pin 7 to pin 8.
- [ ] **Copper bridges left by milling:** on thin tracks or between a pad and the ground plane. If you find one, drag the knife tip along the line until it is separated.
- [ ] **Cold joints:** good joints are shiny and cone-shaped; if they are dull, balled or cracked, resolder.
- [ ] **LM386:** the notch or dot marks pin 1; check the orientation.
- [ ] **Q2 (2N3904):** flat face towards you, legs down, left to right is E - B - C, matching the E, B and C pads.
- [ ] **Electrolytics (Ce, Co, Ca, C5, C6, C7, C9):** the grey stripe is the negative lead and goes to the pad without the + sign.
- [ ] **+5 V wire (blue):** it must join LM386 pin 6 to pad 1 of Rb1 and touch only pin 6, not pins 5 or 7 or the Dupont header.
- [ ] **Cut-off leads:** no trimmed lead may touch a neighbouring pad.
- [ ] **Colour codes:** Rb1 (yellow, violet, black, red, brown) and Rb2 (red, black, black, red, brown). Do not rely on a photo: confirm with the multimeter in Phase C.

## Phase B: continuity, grounds and shorts (unpowered)

Goal: make sure everything that must be grounded is, and nothing else is. Multimeter on continuity; fixed probe on the GND pin of J5.

**These pads must beep to GND**

| Pad | If it does not beep |
|---|---|
| Rb2, end opposite the base | pad not grounded: add a wire link to the plane |
| Ra2, end opposite ADCN | same |
| Rpd, end opposite the photodiode | same |
| Re2, end opposite the emitter | same |
| Ce, − lead | same |
| R4, end opposite ZB2 | same |
| LM386 pins 2 and 4 | same |
| C6, − lead | same |
| Cd2, one end | same |

**These pairs must NOT beep**

| Pair | Expected |
|---|---|
| J5 +5 V to J5 GND | no beep; about 10 to 20 kΩ |
| LM386 pin 1 to pin 2 | no beep |
| LM386 pin 5 to GND | no beep (C9 and C8 block DC) |
| LM386 pin 6 to GND | no beep |
| Q2 base to GND | no beep (a few kilo-ohms) |
| Q2 collector to emitter | no beep |

**These must read a specific value**

| Pair | Expected |
|---|---|
| LM386 pin 1 to pin 8 | ≈ 1.3 kΩ (internal LM386 resistance; C7 blocks DC) |
| LM386 pin 6 to pad 1 of Rb1 | beeps (it is the blue wire) |

If a pair that should beep does not, or one that should not beep does, fix it now and repeat the whole phase before applying power.

## Phase C: values and polarities (unpowered)

Goal: confirm that every component is what it should be. Measure with **one leg desoldered**; in circuit the reading is lower than the real value because of parallel paths.

**Resistors**

| Resistor | Value | Bands (5-band) | Measured |
|---|---|---|---|
| Rb1 | 47 kΩ | yellow, violet, black, red, brown | |
| Rb2 | 20 kΩ | red, black, black, red, brown | |
| Re2 | 1 kΩ | brown, black, black, brown, brown | |
| Rc | 2 kΩ | red, black, black, brown, brown | |
| Ra1 | 22 kΩ | red, red, black, red, brown | |
| Ra2 | 10 kΩ | brown, black, black, red, brown | |
| Rpd | 22 kΩ | red, red, black, red, brown | |
| Rs | 1 kΩ | brown, black, black, brown, brown | |
| R4 | 10 Ω | brown, black, black, gold, brown | |

For 4-band resistors the colours change: 10 kΩ is brown, black, orange; 2 kΩ is red, black, red.

**Typical in-circuit readings**

| In-circuit measurement | Result | Why |
|---|---|---|
| Across Rb1 | ≈ 24 kΩ | 47 kΩ in parallel with Rb2 plus the Ra chain |
| Across Rb2 | ≈ 15.8 kΩ | 20 kΩ in parallel with Rb1 plus the Ra chain |
| Across Rc | ≈ 2 kΩ | Rc only |

**Capacitors**

- Cin and Cd2 (100 nF) are marked 104; C8 (47 nF) is marked 473.
- The seven electrolytics (Ce, Co, Ca, C5, C6, C7 at 10 µF and C9 at 220 µF) have the **grey stripe on the negative lead**. The + pad goes to: Ce to the emitter, Co to the collector, Ca to ADCN, C5 to the VR4 wiper, C7 to pin 1, C6 to pin 7, C9 to pin 5.
- A reversed electrolytic leaks and heats up; it is a common cause of high current draw.

## Phase D: first power-up and current draw

Goal: apply power safely and check that consumption is normal. From here on the board is **live**.

1. Supply at **5.0 V** with a **30 mA** limit. No photodiode, no speaker, no ESP32 on the ADC header.
2. Connect +5 V and GND to J5 with the right polarity and switch on.
3. Watch the supply current and voltage for 10 seconds.
4. Measure LM386 pin 6 to GND: it must be 5.0 V.
5. Touch each electrolytic and the LM386 with a finger: all must be cold.

| Current | Meaning | Next step |
|---|---|---|
| Under 3 mA | LM386 unpowered | check the blue wire to pin 6 and Phase B |
| 5 to 7 mA | normal | continue to Phase E |
| 8 to 15 mA | something wrong, almost surely the LM386 | Phase F |
| Over 20 mA | short or reversed electrolytic | power off, Phases A and B |

Expected idle budget: LM386 about 4 mA, Q2 0.75 mA, Ra1/Ra2 chain 0.15 mA and base divider 0.07 mA, about 5 mA in total.

If the supply voltage collapses (for example from 5 V to 2.5 V) when you connect the board, switch off: there is a short or the supply cannot deliver the current. Measure the resistance between +5 V and GND unpowered; it should be about 10 to 20 kΩ.

## Phase E: Q2 stage voltages

Goal: check Q2 bias and the dividers. Black probe on GND; no photodiode.

| Point | Expected at 5.0 V | Tolerance |
|---|---|---|
| Rb1 pad 1 (+5 V) | 5.0 V | ±0.2 |
| Q2 base (BB) | 1.44 V | ±0.1 |
| Q2 emitter | 0.78 V | ±0.1 |
| Q2 collector | 3.45 V | ±0.3 |
| ADCN | 1.56 V | ±0.1 |
| Rb2 ground pad | 0 V | |
| PDA (no photodiode) | 0 V | |

**Cross-checks**

- The base must be 0.6 to 0.7 V above the emitter.
- The drop across Rb1 (5.0 − 1.44) is 3.56 V; with 47 kΩ that is about 75 µA, which is what leaves through Rb2 (1.44 V over 20 kΩ = 72 µA) plus the base current.
- The collector current is the drop across Rc divided by 2 kΩ: about 0.75 mA.

**If it does not match**

| Reading | Probable cause |
|---|---|
| Base 2.3 V, emitter and collector ≈ 1.6 V | Q2 saturated: Rb2 not grounded or Rb1 too small |
| Base 1.44 V, emitter 0 V, collector 5 V | Q2 not conducting: E, B, C swapped, Q2 damaged or Re2 open |
| Base near 0 V | Rb1 open or no +5 V |
| ADCN ≈ 3.8 V | Ra1 is 3.3 kΩ instead of 22 kΩ, or Ra2 not grounded |
| Low emitter and high collector | Ce reversed and leaking to ground |

## Phase F: LM386 voltages

Goal: find faults around the audio amplifier. Board powered at 5.0 V, black probe on GND, no speaker.

| Pin | Function here | Expected |
|---|---|---|
| 1 | gain, C7 (+) | not 0 V; ≈ 1 V as a guide |
| 2 | input −, to ground | 0 V |
| 3 | input +, from C5 | ≈ 0 V |
| 4 | ground | 0 V |
| 5 | output, to C9 and C8 | ≈ 2.4 V |
| 6 | supply | 5.0 V |
| 7 | bypass, C6 (+) | ≈ 2.4 V |
| 8 | gain, C7 (−) | not 0 V; ≈ 1 V as a guide |

**Typical case: pin 5 high (≈ 4 V) and pins 1 and 8 at 0 V**

1. Power off. If pin 1 beeps to pin 2, remove the solder or copper bridge between those pads (Phase A).
2. Repeat: pin 1 to pin 2 must not beep; pin 1 to pin 8 should read about 1.3 kΩ.
3. Power on with the 30 mA limit and measure pins 1, 5 and 8 again. Normally pin 5 now drops to ≈ 2.4 V.
4. If pin 5 is still high, remove C7 (one leg is enough) and measure again. If that fixes it, C7 was reversed or shorted: refit it with + on pin 1.
5. If still high, also remove C6 and C8 to separate their effects.
6. If pin 5 is still high with all of them removed, the LM386 may have been damaged by the short: replace it.

After the fix, the current should drop to about 5 to 7 mA.

## Phase G: signal test and audio output

Goal: check that the signal passes through the receiver from input to speaker. Only once Phases D to F are good.

**1. Speaker and volume**

- Connect the speaker to LS+ and LS−, with VR4 (10 kΩ pot) at mid-travel. The + of C9 goes to pin 5.
- Power on with a 300 mA limit. At idle there should be a very soft hiss.
- Touch the VR4 wiper (or pin 3) with a fingertip: you should hear a 50 Hz hum. That proves the LM386 and speaker work.

**2. Injected tone (no photodiode)**

- Play a 1 kHz tone from a phone at low volume through a 10 kΩ resistor into the ROUT pin of VR4. The cable ground goes to GND. You should hear the tone.
- Move the injection to the Q2 base through a 100 kΩ resistor, volume very low: it sounds louder because Q2 and the LM386 amplify it. If you hear nothing, the fault lies between Q2 base and ROUT (Q2, Co or the signal path).

**3. With the photodiode**

- Connect the photodiode: cathode to +5 V and anode to pad PDA.
- In the dark PDA should be ≈ 0 V; with steady light it rises a few tenths of a volt (Rpd 22 kΩ) and the collector DC barely changes, because Cin blocks DC.
- Aim the modulated laser at the photodiode: you should hear the modulation in the speaker.

| Symptom | Check |
|---|---|
| Nothing at all, not even the hum | speaker or C9 reversed, LS wired backwards, pin 5 stuck at 4 V (Phase F) |
| Hum yes, tone no | Co, VR4 (ROUT and GND pins) or C5 |
| Sound but distorted | input level too high, Q2 saturated (Phase E) |
| Lots of hiss or hum | common ground, long wiring, power supply |

## Phase H: output to the ESP32 (ADC)

Goal: read the signal from the ESP32 without damaging it or adding noise. Only once audio works in the speaker.

1. **Option A (recommended):** the receiver on its own 5 V supply and the ESP32 on USB from the PC. Only **GND** and the signal are shared.
2. Connect the receiver ADC header to **GPIO34** of the ESP32 and its GND to the ESP32 GND. Never bring 5 V to an ESP32 pin.
3. Before connecting, measure ADCO (ADC output) with the multimeter: it should be ≈ 1.5 V, within the 3.3 V the ESP32 accepts.
4. Load `firmware/esp32/laser_receiver_esp32/`. At idle with no signal it should report a mean near 1.5 V and a small peak-to-peak value.
5. With the tone or the modulated laser, the peak-to-peak value must rise.

| Result | Probable cause |
|---|---|
| Mean near 0 or near 3300 mV | ADCN out of range: Phase E |
| High peak-to-peak at idle | noise: common ground, long wires, shared supply |
| ESP32 resets | supply sag: do not power it from the receiver |
| Erratic readings | use an ADC1 pin (GPIO34), not an ADC2 one |

## Symptoms and probable causes

| Symptom | Probable cause | Where to look |
|---|---|---|
| Current over 20 mA | pin 1 shorted to ground, reversed electrolytic, solder bridge | Phases B, C and F |
| Supply drops from 5 V to 2.5 V | short between +5 V and GND, or current limit too low | +5 V to GND resistance, unpowered |
| Q2 saturated: base 2.3 V, emitter and collector ≈ 1.6 V | Rb2 not grounded, or Rb1 too small | Phases B, C and E |
| Q2 not conducting: collector 5 V, emitter 0 V | Q2 legs swapped, Re2 open | Phases A and E |
| ADCN ≈ 3.8 V | Ra1 is 3.3 kΩ or Ra2 not grounded | Phases B and C |
| LM386 pin 5 not at 2.4 V | pin 1 to ground, C7 or LM386 damaged | Phase F |
| Pin 7 not at 2.4 V | C6 reversed or bridge between pins 7 and 8 | Phases A and F |
| 50 Hz hum with no signal | bad ground, VR4 high, long wiring | Phase G |
| Silence with injected signal | Co, VR4, C5 or C9 reversed | Phase G |
| Distortion | input level too high, Q2 saturated | Phases E and G |
| ADC noise | supply shared with the ESP32 | Phase H |

## Log sheet

Fill in the Measured column and tick if it matches the expected value.

| Point | Expected at 5.0 V | Measured | OK |
|---|---|---|---|
| Total current | 5 to 7 mA | | |
| +5 V at LM386 pin 6 | 5.0 V | | |
| Q2 base | 1.44 V | | |
| Q2 emitter | 0.78 V | | |
| Q2 collector | 3.45 V | | |
| ADCN | 1.56 V | | |
| LM386 pin 1 | not 0 V; ≈ 1 V as a guide | | |
| LM386 pin 2 | 0 V | | |
| LM386 pin 3 | ≈ 0 V | | |
| LM386 pin 4 | 0 V | | |
| LM386 pin 5 | ≈ 2.4 V | | |
| LM386 pin 7 | ≈ 2.4 V | | |
| LM386 pin 8 | not 0 V; ≈ 1 V as a guide | | |
| Pin 1 to pin 2, unpowered | no beep | | |
| Pin 1 to pin 8, unpowered | ≈ 1.3 kΩ | | |
| PDA without photodiode | 0 V | | |
| ADCO before the ESP32 | ≈ 1.5 V | | |
