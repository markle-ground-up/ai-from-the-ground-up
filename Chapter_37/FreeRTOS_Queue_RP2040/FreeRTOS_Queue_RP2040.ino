// SPDX-License-Identifier: MIT
/**
 * @file FreeRTOS_Queue_RP2040.ino
 * @brief AI from the Ground Up - Chapter 37.
 * @author Brian A. Markle
 * @date 30 December 2026
 * @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
 * @note Original and author-adapted companion project code.
 * @note Developed and adapted for the book with AI assistance.
 * @note Project attribution; preserve third-party credits and licenses.
 * @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.
 */

// Chapter 37 extension: separate acquisition and inference with FreeRTOS.
// Board: Cytron Maker Pi RP2040, Earle Philhower Arduino-Pico core.
// In Arduino IDE choose Tools > Operating System > FreeRTOS SMP
// (arduino-cli FQBN option os=freertos) before compiling.
// USB serial only. All inputs are fixed synthetic signed-int8 feature codes
// (scale 1/16), the same values and integer rule as TinyML_RP2040.ino.
#include <Arduino.h>
#include <FreeRTOS.h>
#include <task.h>
#include <queue.h>

/** @brief One acquired feature vector with its sequence number. */
struct Sample {
  uint32_t seq;      // sequence number assigned by the acquisition task
  int8_t x[2];       // quantized feature codes
};

static const int8_t kSamples[][2] = {{8,4},{2,8},{12,8},{3,0},{3,0}};
static const int32_t kExpected[] = {48, -40, 80, 4, 4};   // expected accumulators
static const int8_t kWeights[2] = {12, -4};
static const int32_t kBias = -32;                          // -0.125 / (1/256)

static const uint32_t kPeriodMs = 100;    // acquisition period T (f = 10 Hz)
static const uint32_t kTotal = 20;        // samples to produce, then stop
static QueueHandle_t queue;               // bounded queue of complete vectors
// 'dropped' is written by the acquisition task and read by the inference task, which may run
// on the other core (FreeRTOS SMP). volatile alone does not make that safe, so every access
// goes through a short critical section.
static uint32_t dropped = 0;              // queue-full events (not silent)
static uint32_t mismatches = 0;           // used only by the inference task

/** @brief Count one dropped sample inside a critical section. */
static void addDropped() { taskENTER_CRITICAL(); ++dropped; taskEXIT_CRITICAL(); }
/**
 * @brief Read the dropped-sample count inside a critical section.
 * @return Number of dropped samples.
 */
static uint32_t readDropped() { taskENTER_CRITICAL(); uint32_t d = dropped; taskEXIT_CRITICAL(); return d; }

/**
 * @brief Integer score of the quantized rule (same rule as TinyML_RP2040).
 * @param x Two signed 8-bit feature codes.
 * @return 32-bit accumulator.
 */
static int32_t score(const int8_t *x) {
  // Wider accumulator: int8 products and sums can exceed the int8 range.
  return int32_t(x[0]) * kWeights[0] + int32_t(x[1]) * kWeights[1] + kBias;
}

/**
 * @brief Periodic task: every kPeriodMs, queue the next sample without blocking; count a full queue as a drop.
 * The FreeRTOS task parameter is not used.
 */
static void acquisitionTask(void *) {
  TickType_t last = xTaskGetTickCount();
  for (uint32_t seq = 0; seq < kTotal; ++seq) {
    Sample s;
    s.seq = seq;
    s.x[0] = kSamples[seq % 5][0];
    s.x[1] = kSamples[seq % 5][1];
    // Do not block the periodic task: count a full queue as a dropped sample.
    if (xQueueSend(queue, &s, 0) != pdPASS) addDropped();
    vTaskDelayUntil(&last, pdMS_TO_TICKS(kPeriodMs));
  }
  vTaskDelete(nullptr);
}

/**
 * @brief Inference task: score each queued sample, check it, print it, then print the summary.
 * The FreeRTOS task parameter is not used.
 */
static void inferenceTask(void *) {
  uint32_t processed = 0;
  Sample s;
  while (processed + readDropped() < kTotal) {
    if (xQueueReceive(queue, &s, pdMS_TO_TICKS(1000)) == pdPASS) {
      uint32_t t0 = micros();
      int32_t acc = score(s.x);
      uint32_t dt = micros() - t0;
      int label = (acc >= 0) ? 1 : 0;
      if (acc != kExpected[s.seq % 5]) ++mismatches;
      Serial.printf("seq=%lu acc=%ld label=%d infer_us=%lu\n",
                    (unsigned long)s.seq, (long)acc, label, (unsigned long)dt);
      ++processed;
    }
  }
  Serial.printf("processed=%lu dropped=%lu mismatches=%lu\n",
                (unsigned long)processed, (unsigned long)readDropped(),
                (unsigned long)mismatches);
  vTaskDelete(nullptr);
}

/** @brief Print the settings, create the queue and start both tasks. */
void setup() {
  Serial.begin(115200);
  // Interactive USB demonstration: wait until the Serial Monitor is open so no output is lost.
  // For a standalone (unplugged-from-PC) program, remove the wait.
  while (!Serial) delay(10);
  delay(1000);
  Serial.println("sketch=FreeRTOS_Queue_RP2040 v1.0");
  Serial.printf("clock_hz=%lu period_ms=%lu queue_len=4\n",
                (unsigned long)rp2040.f_cpu(), (unsigned long)kPeriodMs);
  queue = xQueueCreate(4, sizeof(Sample));
  if (queue == nullptr) {
    Serial.println("queue allocation failed");
    return;
  }
  // Inference has the higher priority so the queue is normally drained.
  if (xTaskCreate(inferenceTask, "infer", 1024, nullptr, 2, nullptr) != pdPASS ||
      xTaskCreate(acquisitionTask, "acquire", 1024, nullptr, 1, nullptr) != pdPASS) {
    Serial.println("task creation failed");
  }
}

/** @brief Idle; the work is done by the FreeRTOS tasks. */
void loop() {
  delay(1000);   // setup() and loop() also run as a FreeRTOS task
}
