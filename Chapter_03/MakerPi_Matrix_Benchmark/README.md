# Cytron Maker Pi RP2040 — matrix multiplication with one and two cores
This optional Chapter 3 project uses Earle Philhower's **Arduino-Pico** board package, not an Arduino Mbed core or FreeRTOS. No motors, sensors or other wiring are needed; disconnect external peripherals and power the board over USB using a normal data cable.

1. Follow the official Arduino-Pico installation guide (https://arduino-pico.readthedocs.io/en/latest/install.html). The Boards Manager URL is https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json .
2. Install the Raspberry Pi Pico/RP2040/RP2350 package from Earle Philhower. Select **Cytron Maker Pi RP2040** (check the board menu), the normal CPU frequency setting, and your board's USB port. Use the supported upload procedure for your board; do not overclock it.
3. Open MakerPi_Matrix_Benchmark.ino with matrix_kernel.h and benchmark_runner.h in the same sketch folder. Verify, upload, and open Serial Monitor at 115200. If the output has already appeared, reset the board with the serial monitor open. Record the core package version and printed actual clock frequency.
4. Each CSV row reports integer or float32 mode, matrix size, the median of five elapsed times for one core and for two cores (microseconds), speedup and verification status. A single warmup precedes each set. Timer includes FIFO dispatch/completion for dual-core processing but excludes input generation, result checks, sorting and printing.
5. Save the output, reset and repeat. Use only PASS measurements. For times that round to zero, speedup is reported NA. If the smallest size is dominated by timer resolution, emphasize larger sizes.

The two cores read identical input arrays; each writes different rows. Core 1 blocks on a software-managed FIFO and sends a completion message. This is a plain Arduino-Pico multicore example; no raw hardware FIFO or task scheduler is used. Both numerical modes use exact small integer inputs represented in the selected type; the validation computes the mathematical expected result independently for every element. Six global 64×64 arrays use 96 KiB; total firmware memory usage will be higher. The sketch compiles for the Cytron Maker Pi RP2040 with Arduino-Pico 6.5.0: 57,368 bytes of flash and 107,120 bytes of global RAM, 40% of the 262,144 bytes the linker makes available (see build_check_arduino-pico_6.5.0.txt). The C++ matrix kernel was also compiled and tested on a host with one and two software workers (host_validation.txt); that check does not validate the board runtime or measure MCU performance.

## Author's board runs

The author uploaded and ran this sketch on a Cytron Maker Pi RP2040 with Arduino-Pico 6.1.1 at 133 MHz (USB only, no peripherals):

- 30 December 2026: two complete runs, 16/16 PASS, dual-core speedup 1.68 to 2.04. Section 3.10 of the book prints the mean of the two runs; history/DRAFT5_VALIDATION.md records them.
- 1 January 2027: two runs of the released v1.0 sketch (Optimize: Small (-Os); 69,720 bytes of flash and 115,932 bytes of global RAM in that build). Both printed the v1.0 version line and clock_Hz=133000000, and all 16 results passed. The unedited serial output is in MakerPi_board_runs_2027-01-01.txt. The two runs agree within 1.3%. Float32 times agree with the book's within about 1%; int32 times were 11–25% slower in this build.

The build check file records an earlier compile with Arduino-Pico 6.5.0; the board runs used 6.1.1.

## Interpreting the results

- Single-core always runs before dual-core, with one warm-up and a median of five, so order effects are possible.
- The full O(n³) verification runs between timed trials and disturbs caches, most at small n.
- At n = 8 the product is only 512 multiply-adds, close to the resolution of micros(); give the larger sizes more weight.
- Two cores cannot truly do better than 2x. Speedups slightly above 2 (the book's 2.04; up to 2.22 for int32 on 1 January 2027) are measurement variation from the order and caching effects above, not extra speed.
