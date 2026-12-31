// SPDX-License-Identifier: MIT
/**
 * @file MakerPi_Matrix_Benchmark.ino
 * @brief AI from the Ground Up - Chapter 3.
 * @author Brian A. Markle
 * @date 30 December 2026
 * @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
 * @note Original and author-adapted companion project code.
 * @note Developed and adapted for the book with AI assistance.
 * @note Project attribution; preserve third-party credits and licenses.
 * @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.
 */

// AI from the Ground Up, Chapter 3.
// Cytron Maker Pi RP2040; Earle Philhower Arduino-Pico core.
// No peripherals are used. Core 1 coordinates through the software FIFO.
#include <Arduino.h>
#include "matrix_kernel.h"

constexpr unsigned MAX_N = 64;
constexpr unsigned TRIALS = 5;
constexpr uint32_t READY = 0x10000;
constexpr uint32_t DONE  = 0x10001;
constexpr uint32_t FLOAT_FLAG = 0x100;

// Six global arrays: 96 KiB total, not allocated on either core's stack.
static int32_t ai[MAX_N*MAX_N], bi[MAX_N*MAX_N], ci[MAX_N*MAX_N];
static float af[MAX_N*MAX_N], bf[MAX_N*MAX_N], cf[MAX_N*MAX_N];
static_assert(sizeof(float)==4 && sizeof(int32_t)==4,
              "This experiment assumes 32-bit values.");

/** @brief Core 1 setup: tell core 0 that core 1 is ready. */
void setup1() {
  rp2040.fifo.push(READY);
}

/** @brief Core 1 loop: wait for a job, calculate the second half of the rows, then signal DONE. */
void loop1() {
  uint32_t job = rp2040.fifo.pop();  // Wait for a job from core 0.
  unsigned n = job & 0xff;
  if (job & FLOAT_FLAG)
    multiplyRows(af,bf,cf,n,n/2,n);
  else
    multiplyRows(ai,bi,ci,n,n/2,n);
  rp2040.fifo.push(DONE);           // Signal after finishing all assigned rows.
}

#include "benchmark_runner.h"

/** @brief Core 0 setup: run every type and size once and print the results as CSV. */
void setup() {
  Serial.begin(115200);
  // Interactive USB demonstration: wait until the Serial Monitor is open so no output is lost.
  // For a standalone (unplugged-from-PC) program, remove the wait.
  while (!Serial) delay(10);
  delay(1000);
  // Wait for setup1 to complete before starting either experiment.
  if (rp2040.fifo.pop() != READY) {
    Serial.println("ERROR: unexpected startup message");
    return;
  }
  Serial.println("# sketch=MakerPi_Matrix_Benchmark v1.0");
  Serial.print("# clock_Hz="); Serial.println(rp2040.f_cpu());
  Serial.println("type,n,single_us,dual_us,speedup,validation");
  const unsigned sizes[] = {8,16,32,64};
  for (unsigned n : sizes) {
    runCase("int32",ai,bi,ci,n,0);
    runCase("float32",af,bf,cf,n,FLOAT_FLAG);
  }
  Serial.println("# Complete. Reset to repeat.");
}
/** @brief Core 0 loop: idle; reset the board to repeat the benchmark. */
void loop() { delay(1000); }
