// Laser receiver -> Arduino Nano: lectura de la JADC header (receiver ADC pin)
// Connection: JADC "ADC" -> A0 ; JADC "GND" -> Nano GND (common ground with the receiver)
// Serial Monitor / Plotter at 250000 baud.
//
// The Nano reads 0..1023 with a 5 V reference -> the idle point (~1.6 V) shows up around 330.
//
// MODO_PLOTTER = 1 : sends every sample (to view the waveform in the Serial Plotter)
// MODO_PLOTTER = 0 : every 0.5 s prints mean, min, max, Vpp and estimated frequency

#define MODO_PLOTTER 1

#define PIN_ADC A0
#define FS_HZ   2000          // the Nano can reach ~8 kHz, but the serial link limits plotter mode
#define WINDOW_MS 500        // statistics window (mode 0)

const unsigned long Ts_us = 1000000UL / FS_HZ;
unsigned long tNext;

// --- statistics (mode 0) ---
const unsigned long N_VENT = (unsigned long)FS_HZ * WINDOW_MS / 1000;
unsigned long n = 0;
int vmin = 1023, vmax = 0;
unsigned long suma = 0;
float dc = 330;               // slow mean tracker (to detect cycles)
bool alto = false;
unsigned long ciclos = 0;
int histeresis = 10;

void estadisticas(int v) {
  if (v < vmin) vmin = v;
  if (v > vmax) vmax = v;
  suma += v;
  dc += ((float)v - dc) * 0.004f;
  float x = (float)v - dc;
  if (!alto && x > histeresis) { alto = true; ciclos++; }
  else if (alto && x < -histeresis) { alto = false; }

  if (++n >= N_VENT) {
    int media = suma / n;
    int vpp = vmax - vmin;
    float f = ciclos * 1000.0f / WINDOW_MS;
    float vppV = vpp * 5.0f / 1023.0f;
    Serial.print(F("mean=")); Serial.print(media);
    Serial.print(F("  min="));  Serial.print(vmin);
    Serial.print(F("  max="));  Serial.print(vmax);
    Serial.print(F("  Vpp="));  Serial.print(vpp);
    Serial.print(F(" (~"));     Serial.print(vppV, 2); Serial.print(F(" V)"));
    Serial.print(F("  f~"));    Serial.print(f, 0);    Serial.print(F(" Hz  "));
    if (vmax >= 1020 || vmin <= 3)   Serial.println(F("-> CLIPPING: lower the volume"));
    else if (vpp < 6)                Serial.println(F("-> no signal"));
    else                             Serial.println(F("-> OK"));
    histeresis = max(6, vpp / 4);
    n = 0; suma = 0; vmin = 1023; vmax = 0; ciclos = 0;
  }
}

void setup() {
  Serial.begin(250000);
  tNext = micros();
}

void loop() {
  while ((long)(micros() - tNext) < 0) { }   // fixed-period sampling
  tNext += Ts_us;
  int v = analogRead(PIN_ADC);
#if MODO_PLOTTER
  Serial.println(v);
#else
  estadisticas(v);
#endif
}
