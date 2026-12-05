#!/usr/bin/env python3
"""Plays through the PC speakers the signal read by the Nano (sketch nano_audio_8k.ino).

Install:     pip install pyserial sounddevice numpy scipy
Usage:       python laser_audio_player.py COM5            (Windows)
            python laser_audio_player.py /dev/ttyUSB0    (Linux)
Options:     --gain 20   volume (raise until it sounds right)
            --hp 300        high-pass in Hz (removes the 50 Hz hum)
            --lp 3400       low-pass in Hz
            --wav sal.wav   also saves a WAV
Ctrl+C to stop.
"""
import argparse, sys, wave
import numpy as np
from scipy import signal
import serial, sounddevice as sd

FS = 8000          # samples/s from the Nano
FS_OUT = 48000     # audio output (multiple of 8000)
BLOQUE = 400       # samples per block (50 ms)

ap = argparse.ArgumentParser()
ap.add_argument("port")
ap.add_argument("--baud", type=int, default=250000)
ap.add_argument("--gain", type=float, default=15.0)
ap.add_argument("--hp", type=float, default=300.0)
ap.add_argument("--lp", type=float, default=3400.0)
ap.add_argument("--wav", default=None)
a = ap.parse_args()

sos_hp = signal.butter(4, a.hp, "hp", fs=FS, output="sos")
sos_lp = signal.butter(4, min(a.lp, FS / 2 - 100), "lp", fs=FS, output="sos")
zi_hp = np.zeros((sos_hp.shape[0], 2)); zi_lp = np.zeros((sos_lp.shape[0], 2))

def decodificar(buf):
    """buf: bytes; returns (int sample array, leftover bytes). Resyncs on bit 7."""
    b = np.frombuffer(buf, dtype=np.uint8)
    out = []; i = 0
    while i + 1 < len(b):
        if b[i] & 0x80 and not (b[i + 1] & 0x80):
            out.append(((int(b[i]) & 0x07) << 7) | int(b[i + 1])); i += 2
        else:
            i += 1                      # sync lost: advance one byte
    return np.array(out, dtype=float), bytes(b[i:])

ser = serial.Serial(a.port, a.baud, timeout=1)
ser.reset_input_buffer()
stream = sd.OutputStream(samplerate=FS_OUT, channels=1, dtype="float32", latency="high")
stream.start()
wav = None
if a.wav:
    wav = wave.open(a.wav, "wb"); wav.setnchannels(1); wav.setsampwidth(2); wav.setframerate(FS_OUT)

print(f"Playing… gain {a.gain}, high-pass {a.hp:.0f} Hz. Ctrl+C to stop.")
resto = b""
try:
    while True:
        resto += ser.read(BLOQUE * 2)
        v, resto = decodificar(resto)
        if len(v) == 0:
            continue
        x = (v - 512.0) / 512.0                      # -1..1
        x, zi_hp = signal.sosfilt(sos_hp, x, zi=zi_hp)   # removes DC and 50 Hz hum
        x, zi_lp = signal.sosfilt(sos_lp, x, zi=zi_lp)
        x = np.clip(x * a.gain, -1.0, 1.0)
        y = signal.resample_poly(x, FS_OUT // FS, 1).astype("float32")
        stream.write(y)
        if wav:
            wav.writeframes((y * 32767).astype("<i2").tobytes())
except KeyboardInterrupt:
    pass
finally:
    stream.stop(); ser.close()
    if wav: wav.close()
