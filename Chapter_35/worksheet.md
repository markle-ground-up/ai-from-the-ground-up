# 35.4 | Messaging: Measure sampling completeness and data freshness

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

Add sequence numbers and timestamps to an invented stream of eight scheduled readings. Sequence numbers identify record order; a timestamp records when a reading was obtained. A delayed reading is different from a missing one.

| Quantity | Fictional observation |
| --- | --- |
| Scheduled | 8 readings |
| Received | 6 unique readings |
| Duplicate | 1 repeated record |
| Missing | 2 planned readings |

## Worked interpretation
Coverage = 6/8 = 75%. The duplicate does not increase coverage. For a record sampled at 2.0 s and processed at 2.4 s, age at processing is 0.4 s; this is scenario arithmetic, not measured network latency.

## Project extension
Extend the local simulated message router with a record sequence and sample time. Define which records are eligible for aggregation; report unique count, missing count and age. Keep all records fictional; no MQTT server or hardware is required.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If seven of eight unique readings arrive, coverage is 87.5%. A delayed reading may still be useful if its age meets the requirement.

## MQTT wildcards, QoS and retained messages (fictional)
- Filter `lab/+/summary` matches `lab/sensor/summary` but not
  `lab/sensor/deep/summary`; `lab/#` matches both. Verify with
  `topic_matches` in `iot_project.py`.
- QoS 0 may drop a message, QoS 1 may deliver it twice (deduplicate by
  sequence number), QoS 2 delivers exactly once in this simulation.
  Which level fits a temperature summary, and which fits a door alarm?
- A retained message is the last value on a topic, sent to a subscriber
  that connects later. What stale-data risk does that create, and how
  would a timestamp or age limit mitigate it?
