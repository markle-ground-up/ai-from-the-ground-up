# 47.4 | Resource evaluation: Evaluate the embedded prototype against a stated budget

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

For a teaching capstone, require both numerical agreement and resource feasibility. Use the actual build evidence for the four compiled sketches separately from hypothetical timing and memory budgets.

| Allocation | Minimum payload budget |
| --- | --- |
| Working buffers | 2 × 256 bytes = 512 bytes |
| Queue payload | 4 × 32 bytes = 128 bytes |
| Model storage | 1,024 bytes |
| Illustrative total | 1,664 bytes |

## Worked interpretation
These numbers sum to 512 + 128 + 1024 = 1664 bytes. They exclude stacks, queue metadata, alignment, firmware and other overhead; compare real linker and runtime measurements rather than reporting payload as peak RAM.

## Project extension
Prepare an acceptance worksheet for your simulated or physical board route. Include known inputs, expected accumulator, allowed error, timing requirement and memory evidence. Mark unmeasured board properties as pending.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If model storage doubles, the minimum payload total becomes 2,688 bytes. This is still not the real total RAM.
