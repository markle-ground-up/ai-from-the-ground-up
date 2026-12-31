// SPDX-License-Identifier: MIT
/**
 * @file Embedded_Capstone.ino
 * @brief AI from the Ground Up - Chapter 47.
 * @author Brian A. Markle
 * @date 30 December 2026
 * @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
 * @note Original and author-adapted companion project code.
 * @note Developed and adapted for the book with AI assistance.
 * @note Project attribution; preserve third-party credits and licenses.
 * @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.
 */

// Optional Maker Pi RP2040 board exercise; synthetic inputs; no actuator or sensor.
#include <Arduino.h>
const int8_t samples[][2]={{8,4},{2,8},{12,8},{0,0},{3,0},{0,8}};
const bool valid[]={true,true,true,false,true,true};
/**
 * @brief Integer score of the quantized rule: 12 x1 - 4 x2 - 32.
 * @param x Two signed 8-bit feature codes.
 * @return 32-bit accumulator.
 */
int32_t score(const int8_t*x){return int32_t(x[0])*12-int32_t(x[1])*4-32;}
/** @brief Print the decision for each sample, or MISSING for an invalid sample. */
void setup(){
  Serial.begin(115200);
  // Interactive USB demonstration: wait until the Serial Monitor is open so no output is lost.
  // For a standalone (unplugged-from-PC) program, remove the wait.
  while (!Serial) delay(10);
  delay(1000);
  Serial.println("sketch=Embedded_Capstone v1.0");
  for (int i=0;i<6;i++){
    Serial.print(i);Serial.print(", ");
    if(!valid[i])Serial.println("MISSING");
    else Serial.println(score(samples[i])>=0?1:0);
  }
}
/** @brief Idle; reset the board to repeat. */
void loop(){delay(1000);}
