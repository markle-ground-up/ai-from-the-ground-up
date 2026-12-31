# 34.13 | Agent development tools: Evaluate a multi-agent workflow with evidence

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A coordinated system can be more accurate or faster, but neither property follows merely from adding agents. Use a held-out set of fictional tasks and compare identical inputs, budgets and permission rules.

| Design | Correct results | Illustrative mean time |
| --- | --- | --- |
| Single coordinator | 18/20 correct | 0.40 s/task |
| Two-role workflow | 19/20 correct | 0.50 s/task |
| Two-role with parallel collection | 19/20 correct | 0.30 s/task |

## Worked interpretation
The two-role workflow improves correctness from 90% to 95% in this toy comparison, an increase of 5 percentage points. Parallel collection reduces mean time from 0.50 s to 0.30 s: speedup 0.50/0.30 = 1.67. These are authored values, not measured inference benchmarks.

## Project extension
Use the same 20 fictional tasks in each design; predeclare expected results, safe stopping and limits. Record correctness, abstentions, elapsed time and permitted-operation failures separately. Verify that adding roles does not expand authorization.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If the multi-agent design correctly handles 16 of 20 tasks, what is its accuracy? 80%. A faster result does not establish that its actions were authorized.
