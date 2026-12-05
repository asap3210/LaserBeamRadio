// Laser receiver -> Arduino Nano -> PC, "S16 little-endian" format (understood by Audacity and Spectrum Lab)
// JADC "ADC" -> A0 ; JADC "GND" -> Nano GND.
// Sends 8000 signed 16-bit samples/s (2 bytes, low byte first) at 250000 baud.
//
//  SYNC = 0 -> pure continuous stream -> to RECORD to a file and import it into Audacity.
//  SYNC = 1 -> inserts a 0x8000 marker every 256 samples -> for live use in Spectrum Lab
//              (port settings in Spectrum Lab:  250000,8-N-1,S16,SYNC,1 )
#define SYNC 0
#define FS_HZ 8000UL
#define GAIN 32          // 10 bits -> 16 bits: (v-512)*32 ; a 6-count tone -> ~190 of 32767

const unsigned long Ts_us = 1000000UL / FS_HZ;
unsigned long tNext;
uint8_t cuenta = 0;

void setup() {
  Serial.begin(250000);
  ADCSRA = (ADCSRA & 0xF8) | 0x05;   // fast ADC (prescaler 32)
  tNext = micros();
}

void loop() {
  while ((long)(micros() - tNext) < 0) { }
  tNext += Ts_us;
#if SYNC
  if (cuenta++ == 0) { Serial.write((uint8_t)0x00); Serial.write((uint8_t)0x80); }  // 0x8000 marker
#endif
  int16_t s = (int16_t)(analogRead(A0) - 512) * GAIN;   // never reaches -32768
  Serial.write((uint8_t)(s & 0xFF));
  Serial.write((uint8_t)(s >> 8));
}
