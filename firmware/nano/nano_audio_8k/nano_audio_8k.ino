// Laser receiver -> Arduino Nano -> PC (audio)
// JADC "ADC" -> A0 ; JADC "GND" -> Nano GND.
// Muestrea A0 a 8000 Hz y sends every sample (10 bits) en 2 bytes por USB a 250000 baud:
//   byte1 = 0x80 | (v >> 7)      (bit 7 = 1 marks the start of a sample)
//   byte2 = v & 0x7F
// The PC (laser_audio_player.py) filters the 50 Hz hum and plays it.

#define FS_HZ 8000UL
const unsigned long Ts_us = 1000000UL / FS_HZ;   // 125 us
unsigned long tNext;

void setup() {
  Serial.begin(250000);
  // Faster ADC: prescaler 32 (~38 kHz ADC clock, conversion ~34 us)
  ADCSRA = (ADCSRA & 0xF8) | 0x05;
  tNext = micros();
}

void loop() {
  while ((long)(micros() - tNext) < 0) { }
  tNext += Ts_us;
  int v = analogRead(A0);
  Serial.write((uint8_t)(0x80 | (v >> 7)));
  Serial.write((uint8_t)(v & 0x7F));
}
