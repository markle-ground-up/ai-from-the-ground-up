# 36.4 | Platform selection: Compare edge and cloud processing with a common workload

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

Choose an architecture from measured or estimated constraints, not the word edge or cloud. A processing deadline is the latest acceptable completion time. For this toy case the requirement is 50 ms per sample.

| Option | Scenario latency | 50 ms requirement |
| --- | --- | --- |
| Local | 15 ms | Meets deadline |
| Remote | 87 ms | Misses deadline |
| Hybrid | 35 ms | Meets deadline |

## Worked interpretation
For 100 planned operations, if 92 finish within the deadline, the deadline-meeting fraction is 92%. A local solution can avoid a network round trip, but model capacity, data handling, maintenance and energy still affect the choice.

## Project extension
Use the Chapter 36 software scenario. Vary the assumed communication duration and compute which option meets the deadline. Clearly separate estimates from timings measured on real devices.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If remote communication improves by 40 ms, 87 − 40 = 47 ms; the scenario now meets the deadline.
