# 46.4 | Project extension: Separate answer quality, evidence and abstention

All values are fictional teaching scenarios, not hardware or real-world performance measurements.

A grounded assistant must distinguish when it can answer using supplied records and when the evidence is insufficient. For this fictional assessment, ten questions have predetermined expected behavior.

| Question group | Total | Expected behavior met |
| --- | --- | --- |
| Answerable questions | 6 | 5 supported answers |
| Unanswerable questions | 4 | 3 correct abstentions |

## Worked interpretation
Supported-answer rate among answerable questions is 5/6 = 83.33%; correct-abstention rate among unanswerable questions is 3/4 = 75%. Overall expected behavior agreement is 8/10 = 80%. Citation presence alone does not prove the claim is supported.

## Held-out evaluation of the supplied baseline

The program's 5 development questions were authored with the documents, so its 5/5 there proves little. Its 8 held-out questions (paraphrase, punctuation, negation and unanswerable cases) have expected behaviour fixed before running, with this pass criterion stated before evaluation: at least 6/8 correct source/abstention and every claim supported. The baseline scores 5/8 correct and 6/6 supported claims, so it **fails** the criterion. Note the separation: every claim it made was supported, yet it still failed, because it abstained on answerable paraphrases and answered a negated topic. Supported claims, correct sources and correct abstentions are different measurements; report them separately, as in the worked interpretation above.

## Project extension
Develop an independent question set for the local fictional document assistant. Define relevant records, correct responses and required abstentions — and your pass criterion — before running it, and do not tune the system on the held-out questions afterwards. Include at least one paraphrase, one punctuation variant, one negation and one unanswerable question, and report whether your system passes or fails. Compare a retrieval baseline with the optional local model only if approved access is available.

## Evidence record
- Inputs and assumptions:
- Method and calculation:
- Expected result and acceptance criterion:
- Observed result, if actually measured:
- Limitations and next step:

## Check your understanding (with answer)
If an answer cites a record but the record does not support the assertion, mark it unsupported rather than increasing the score. A correct paraphrase of the record counts as supported; an exact quote that does not address the question does not.
