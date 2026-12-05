// Laser receiver -> ESP32: lectura de la JADC header (receiver ADC pin)
// Connection: JADC "ADC" -> GPIO34 ; JADC "GND" -> ESP32 GND
// Serial Monitor / Plotter at 921600 baud.
//
// MODO_PLOTTER = 1 : sends every sample (to view the waveform in the Serial Plotter)
// MODO_PLOTTER = 0 : every 0.5 s prints mean, min, max, Vpp and estimated frequency

#define MODO_PLOTTER 1

#define PIN_ADC 34          // any of GPIO32..39 (ADC1)
#define FS_HZ   4000        // sampling frequency
#define WINDOW_MS 500      // statistics window (mode 0)

const uint32_t Ts_us = 1000000UL / FS_HZ;
uint32_t tNext;

// --- statistics (mode 0) ---
const uint32_t N_VENT = (uint32_t)FS_HZ * WINDOW_MS / 1000;
uint32_t n = 0;
int vmin = 4095, vmax = 0;
uint64_t suma = 0;
float dc = 2000;            // slow mean tracker (to detect cycles)
bool alto = false;
uint32_t ciclos = 0;
int histeresis = 40;

void estadisticas(int v) {
  if (v < vmin) vmin = v;
  if (v > vmax) vmax = v;
  suma += v;
  dc += ((float)v - dc) * 0.002f;
  float x = (float)v - dc;
  if (!alto && x > histeresis) { alto = true; ciclos++; }
  else if (alto && x < -histeresis) { alto = false; }

  if (++n >= N_VENT) {
    int media = (int)(suma / n);
    int vpp = vmax - vmin;
    float f = ciclos * 1000.0f / WINDOW_MS;
    float vppV = vpp * 3.3f / 4095.0f;   // approximate (the ADC is not linear)
    Serial.printf("mean=%4d  min=%4d  max=%4d  Vpp=%4d (~%.2f V)  f~%.0f Hz  ",
                  media, vmin, vmax, vpp, vppV, f);
    if (vmax >= 4090 || vmin <= 5)      Serial.println("-> CLIPPING: lower the volume");
    else if (vpp < 20)                  Serial.println("-> no signal");
    else                                Serial.println("-> OK");
    histeresis = max(20, vpp / 4);
    n = 0; suma = 0; vmin = 4095; vmax = 0; ciclos = 0;
  }
}

void setup() {
  Serial.begin(921600);
  analogReadResolution(12);
  analogSetPinAttenuation(PIN_ADC, ADC_11db);
  tNext = micros();
}

void loop() {
  while ((int32_t)(micros() - tNext) < 0) { }   // fixed-period sampling
  tNext += Ts_us;
  int v = analogRead(PIN_ADC);
#if MODO_PLOTTER
  Serial.println(v);
#else
  estadisticas(v);
#endif
}
