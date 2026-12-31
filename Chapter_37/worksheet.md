# 37.4 | Embedded execution: Calculate queue capacity and a deadline budget

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

For a periodic acquisition task, use sample period T = 100 ms and a bounded queue of four. For this worksheet only, suppose a single inference operation takes 50 ms. The task periods and service times are assumptions until measured on the board.

| Quantity | Illustrative calculation |
| --- | --- |
| Acquisition rate | 1/0.1 = 10 samples/s |
| Inference capacity | 1/0.05 = 20 samples/s |
| Maximum queued items | 4 records |

## Worked interpretation
At 50 ms, inference (20/s) keeps up with acquisition (10/s). If inference instead takes 200 ms per item (5/s), the backlog grows at about 10 − 5 = 5 items/s under a steady-rate approximation. A four-record queue would then fill in about 0.8 s from empty. Real event timing, scheduling and bursts affect the exact first full-queue instant.

## Project extension
Run the software-only calculation first. For the optional Maker Pi RP2040 route, record the actual queue count, processed and dropped items, and elapsed time from normal operation; do not infer performance from compile results.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If inference takes 80 ms, its scenario capacity is 12.5/s; nominal capacity exceeds the 10/s acquisition rate, but burst handling still requires testing.
