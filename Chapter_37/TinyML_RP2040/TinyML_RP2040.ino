// SPDX-License-Identifier: MIT
/**
 * @file TinyML_RP2040.ino
 * @brief AI from the Ground Up - Chapter 37.
 * @author Brian A. Markle
 * @date 30 December 2026
 * @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
 * @note Original and author-adapted companion project code.
 * @note Developed and adapted for the book with AI assistance.
 * @note Project attribution; preserve third-party credits and licenses.
 * @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.
 */

// Select the Earle Philhower Arduino-Pico core and the correct board.
// USB serial only. All inputs are fixed synthetic signed-int8 feature values.
// Interactive USB demonstration: results repeat every 5 s while the Serial Monitor is open,
// so nothing is missed if the monitor is opened late. This is the version run on the board
// (author board run, 30 December 2026).
#include <Arduino.h>
const int8_t samples[][2] = {{8,4},{2,8},{12,8},{3,0},{3,0}};
const int8_t weights[] = {12,-4};
/**
 * @brief Integer score of the quantized rule: 12 x1 - 4 x2 - 32.
 * @param x Two signed 8-bit feature codes.
 * @return 32-bit accumulator; the label is 1 if it is 0 or more.
 */
int32_t score(const int8_t *x) {
  return int32_t(x[0])*weights[0] + int32_t(x[1])*weights[1] - 32;
}
/** @brief Start USB serial at 115200 baud. */
void setup() {
  Serial.begin(115200);
}
/** @brief While the Serial Monitor is open, print the five results, time 10,000 scores and repeat every 5 s. */
void loop() {
  if (!Serial) { delay(100); return; }      // wait for the Serial Monitor
  Serial.println("TinyML inference results (sketch TinyML_RP2040 v5.6):");
  for (auto &x : samples) {
    int32_t acc = score(x);
    Serial.print(acc); Serial.print(" "); Serial.println(acc >= 0 ? 1 : 0);
  }
  const uint32_t count = 10000;
  volatile int32_t checksum = 0;           // volatile: keep the timed loop from being optimized away
  uint32_t start = micros();
  for (uint32_t i = 0; i < count; i++) checksum = checksum + score(samples[i % 5]);
  uint32_t elapsed = micros() - start;
  Serial.print("batch_us="); Serial.println(elapsed);
  Serial.print("checksum="); Serial.println(checksum);
  Serial.println("--------------------");
  delay(5000);
}
