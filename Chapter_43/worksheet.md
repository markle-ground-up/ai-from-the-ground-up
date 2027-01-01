# 43.4 | Responsible AI: Assess the quality of a protective release policy

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A secure release policy should be evaluated separately from answer quality. A fictional report workflow may produce plausible content that still lacks the evidence or approval required for release.

| Authored case category | Cases | Expected outcome |
| --- | --- | --- |
| Valid and supported | 5 | 5 released |
| Missing evidence | 3 | 3 withheld |
| Missing approval | 2 | 2 withheld |

## Worked interpretation
If all ten outcomes agree, policy-case agreement is 100%. The denominator is ten deliberately specified cases, not all possible inputs. No claim about a deployed system follows from this number.

## Project extension
Extend the original local document-release project with fictional cases, including a missing source and an absent approval. Record which condition the policy protects and what human review is expected. Do not test live systems or real credentials.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If nine of ten cases agree, the rate is 90%; a single unsafe disclosure deserves individual review rather than being averaged away.

## Who approved what, exactly? (fictional; added 1 January 2027)
- Why is a boolean `approved=True` weak? Who could set it, and what is
  it bound to? Compare the token in `guard_hardened.py`: principal,
  action, source, answer, expiry, single-use nonce.
- Why do all refusals return the same external denial, while the audit
  log keeps the detailed reason? What could an attacker learn from
  distinct "restricted" vs "unknown" vs "unsupported" replies?
- Released public text can still contain instruction-like wording. How
  is it labelled before downstream use, and why must it never select
  tools or recipients?
