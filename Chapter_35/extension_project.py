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

"""Chapter 35 extension: aliasing, plus MQTT-style QoS/retained simulation.

Synthetic/fictional data, standard library only, no broker or network.
"""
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

## @brief Print the aliasing demonstration (one entry point added 1 January 2027).
def aliasing_demo():
    print("signal_hz rate_hz samples apparent_hz predicted_alias_hz")
    for rate in (10, 40):
        s = sample(9, rate)
        print(f"9 {rate} {len(s)} {apparent_frequency(s, rate):.1f} {alias_frequency(9, rate):.1f}")
    print("note: 8.9 Hz at 40 Hz sampling is zero-crossing counting granularity")
    print("over 10 s, not aliasing; a longer record approaches 9.0 Hz.")

# --- MQTT-style QoS and retained-message simulation (fictional, in-process) ---
# This models delivery *semantics* only; no broker or network is involved.
from iot_project import topic_matches, validate_filter, validate_topic

## @brief Simulate how many times one message is delivered at a QoS level.
#  @param qos       0 (at most once), 1 (at least once) or 2 (exactly once).
#  @param ack_lost  True if the first acknowledgement is lost (fictional fault).
#  @param dropped   True if a QoS 0 message is dropped in transit.
#  @return Number of deliveries to the subscriber.
#  QoS 1 redelivers after a lost ack, so duplicates are possible and the
#  receiver must deduplicate (e.g. by sequence number). QoS 2 uses a
#  two-step handshake so the retry does not deliver a second copy.
def simulate_delivery(qos, ack_lost=False, dropped=False):
    if isinstance(qos, bool) or type(qos) is not int or qos not in (0, 1, 2):  # no True or 1.0 (1 January 2027)
        raise ValueError("qos must be 0, 1 or 2")
    if qos == 0:
        return 0 if dropped else 1
    if qos == 1:
        return 2 if ack_lost else 1
    return 1  # handshake suppresses the duplicate even when an ack is lost

## @brief Tiny retained-message store: last retained message per topic.
class RetainedStore:
    ## @brief Create an empty store.
    def __init__(self):
        self.retained = {}
    ## @brief Store (or, with payload None, clear) a retained message.
    def retain(self, topic, payload):
        validate_topic(topic)  # a retained message needs a concrete topic, not a filter (1 January 2027)
        if payload is None:
            self.retained.pop(topic, None)
        else:
            self.retained[topic] = dict(payload)
    ## @brief Retained messages matching a new subscriber's filter.
    #  A late subscriber receives these immediately on subscribing.
    def for_new_subscriber(self, pattern):
        validate_filter(pattern)  # refuse a malformed filter even when nothing is retained
        return [(t, dict(m)) for t, m in sorted(self.retained.items())
                if topic_matches(pattern, t)]

def mqtt_demo():
    print("qos ack_lost dropped deliveries")
    for qos, ack, drop in [(0, False, True), (0, False, False),
                           (1, True, False), (1, False, False), (2, True, False)]:
        print(qos, ack, drop, simulate_delivery(qos, ack, drop))
    store = RetainedStore()
    store.retain("lab/sensor/summary", {"mean_c": 23.5, "seq": 7})
    store.retain("lab/door/state", {"open": False, "seq": 3})
    print("late subscriber lab/+/summary receives:", store.for_new_subscriber("lab/+/summary"))
    print("late subscriber lab/# receives:", len(store.for_new_subscriber("lab/#")), "retained messages")

if __name__ == "__main__":
    aliasing_demo()
    mqtt_demo()
