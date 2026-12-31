# Author FreeRTOS revised-sketch board rerun (companion v5.4, December 2026)
30 December 2026 | Author-supplied Arduino compile, upload and serial logs
The author reported this output after running the revised companion v5.4 FreeRTOS_Queue_RP2040 sketch on the Cytron Maker Pi RP2040 using FreeRTOS SMP and a 133 MHz clock. The serial header verifies 133 MHz, 100 ms period and queue length 4. Arduino-Pico core version and exact source hash were not separately supplied for this rerun; earlier board tests used core 6.1.1. No physical run was performed independently here.

## Compile and upload (exact author log)
```
Sketch uses 76760 bytes (3%) of program storage space. Maximum is 2093056 bytes.
Global variables use 17640 bytes (6%) of dynamic memory, leaving 244504 bytes for local variables. Maximum is 262144 bytes.
Resetting COM4
Converting to uf2, output size: 186880, start address: 0x2000
Scanning for RP2040 devices
Flashing E: (RPI-RP2)
Wrote 186880 bytes to E:/NEW.UF2
```

## Runtime (exact author log)
```
clock_hz=133000000 period_ms=100 queue_len=4
seq=0 acc=48 label=1 infer_us=2
seq=1 acc=-40 label=0 infer_us=1
seq=2 acc=80 label=1 infer_us=1
seq=3 acc=4 label=1 infer_us=1
seq=4 acc=4 label=1 infer_us=1
seq=5 acc=48 label=1 infer_us=1
seq=6 acc=-40 label=0 infer_us=1
seq=7 acc=80 label=1 infer_us=1
seq=8 acc=4 label=1 infer_us=1
seq=9 acc=4 label=1 infer_us=1
seq=10 acc=48 label=1 infer_us=1
seq=11 acc=-40 label=0 infer_us=1
seq=12 acc=80 label=1 infer_us=1
seq=13 acc=4 label=1 infer_us=1
seq=14 acc=4 label=1 infer_us=1
seq=15 acc=48 label=1 infer_us=1
seq=16 acc=-40 label=0 infer_us=1
seq=17 acc=80 label=1 infer_us=1
seq=18 acc=4 label=1 infer_us=1
seq=19 acc=4 label=1 infer_us=1
processed=20 dropped=0 mismatches=0
```

## Interpretation
20 ordered unique records, all expected integer accumulators and labels; no dropped records or mismatches. 19 reported durations of 1 us, one of 2 us, mean 1.05 us. These timings are close to timer granularity and include instrumentation effects; they are not a precision inference-latency measurement. This is one short synthetic USB-only exercise, not stress, schedule-jitter, sustained reliability, real sensor, model-generalization or power validation. Memory figures are from the build report, not runtime peak stack or heap measurement. The UF2 was written successfully. Source identification is by conversational context (requested revised v5.4), not an independently verified sketch digest.
