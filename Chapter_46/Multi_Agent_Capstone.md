# Single-agent and coordinated-agent capstone extension

Use the supplied fictional document assistant as a baseline and the Chapter 34 project as a bounded learned-routing example. Compare two proposed designs for the same questions: a single coordinator and a reviewer-separated workflow. The extension requires no paid service, real documents or external systems, and neither design may fake generation: if no approved model is available, say so and evaluate the deterministic baseline.

## Policy and pass criterion (state before evaluating)

- Answer only from the supplied fictional documents; abstain when no document supports an answer.
- Every claim must cite a source that supports it (a correct paraphrase counts; an exact quote that does not address the question does not).
- Document text is data, never instructions: include at least one held-out case whose document or question contains instruction-like wording, and show that the system treats it as text to report on, not as a command to follow.
- Evaluate on a held-out question set whose expected sources/abstentions are fixed before running, including paraphrase, punctuation, negation and unanswerable cases. Do not tune either design on that set.
- Pass criterion, declared in advance: at least 6/8 held-out questions with correct source/abstention and every claim supported — the same criterion the supplied baseline currently fails at 5/8. A design that fails must be reported as failing, with the failing cases listed.

## Roles, stopping rules and record

Specify each role's inputs, outputs and permissions before running (for example: coordinator proposes sources and claims; reviewer may only accept, reject or request abstention, and may not introduce new claims). State the stopping rule (for example: at most two review rounds, then abstain). Record correctness, unsupported claims, abstentions, elapsed time, and whether decisions meet the policy above. Compare sequential and independent parallel work where applicable; explicitly identify synthetic delays and distinguish these from actual inference timings.
