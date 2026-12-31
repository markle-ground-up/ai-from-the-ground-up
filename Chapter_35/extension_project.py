# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 35.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 35 extension: aliasing. A 9 Hz sine sampled at two rates (synthetic, standard library only)."""
import math

## @brief Sample a sine wave.
#  @param freq_hz  Signal frequency in hertz.
#  @param rate_hz  Sampling rate in hertz.
#  @param seconds  Duration in seconds.
#  @return List of samples.
def sample(freq_hz, rate_hz, seconds=10.0):
    n = int(seconds * rate_hz)
    return [math.sin(2 * math.pi * freq_hz * k / rate_hz + 0.3) for k in range(n)]

## @brief Estimate frequency from upward zero crossings.
#  @param samples  Sampled signal.
#  @param rate_hz  Sampling rate in hertz.
#  @return Estimated frequency in hertz.
def apparent_frequency(samples, rate_hz):
    """Estimate frequency from upward zero crossings."""
    ups = sum(1 for a, b in zip(samples, samples[1:]) if a < 0 <= b)
    return ups / (len(samples) / rate_hz)

## @brief Calculate the frequency that a sampled signal appears to have.
#  @param freq_hz  True frequency in hertz.
#  @param rate_hz  Sampling rate in hertz.
#  @return Apparent frequency in hertz.
def alias_frequency(freq_hz, rate_hz):
    return abs(freq_hz - rate_hz * round(freq_hz / rate_hz))

if __name__ == "__main__":
    print("signal_hz rate_hz samples apparent_hz predicted_alias_hz")
    for rate in (10, 40):
        s = sample(9, rate)
        print(f"9 {rate} {len(s)} {apparent_frequency(s, rate):.1f} {alias_frequency(9, rate):.1f}")
