# 39.4 | Responsible design: Assess the information a monitoring system actually needs

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A data inventory records which fields an application receives and why they are necessary. A privacy-conscious design avoids collecting identifying data when aggregated equipment readings suffice.

| Field | Decision and reason |
| --- | --- |
| Sample time | Needed for sequence and age |
| Temperature | Needed for monitoring |
| Equipment identifier | Use a non-personal fictional ID |
| Operator name | Not needed for this invented task |

## Worked interpretation
If each of 600 records includes 12 unnecessary bytes, excluding those fields reduces the illustrative payload by 7,200 bytes. Bytes saved are not a measure of privacy. The information eliminated and the purpose of use matter.

## Project extension
Produce a data inventory for the fictional equipment workflow. For each field, state purpose, who may see it, retention requirement and whether aggregation can meet the goal. Use only invented values.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
Why might an aggregated value still need protection? It can reveal sensitive operational patterns.
