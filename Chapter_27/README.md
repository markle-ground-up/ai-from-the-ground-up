# AI from the Ground Up — Chapter 27

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Recurrent neural networks

Use an isolated Python 3.14.11 environment. From the extracted folder, install dependencies with `python -m pip install -r requirements.txt`. Run `python sequence_project.py`. To check the implementation, run `python -m unittest test_project.py`. See reference_run.txt and test_results.txt for recorded runs. The notebook runs the same implementation; use a Jupyter kernel from the same environment (install ipykernel if needed).

Original educational example developed for this book, using the documented public libraries and datasets identified in the chapter.

## Reading the result: a negative result, diagnosed

The headline comparison is deliberately not a win for the chapter's model. With the original configuration (seed 27, plain SGD, lr=0.015, recurrent weights initialized with sd=0.15, hidden size 8, 100 epochs, 12-step windows with the hidden state reset for each window), validation/test RMSE is 0.12633/0.12105 for the RNN, against 0.12840/0.12295 for persistence ("same as last step") and 0.09753/0.09355 for a 13-parameter linear AR(12) fit by least squares. That is, the RNN is about 29% worse than the linear model and only about 1.5% better than persistence. The program prints these margins, plus diagnostics and a small sensitivity sweep; the original configuration remains the headline and no swept configuration is substituted for it.

Why might this happen? The diagnostics printed by the program support several hypotheses, which are not mutually exclusive:

- **The signal suits a linear model.** Two sinusoids plus Gaussian noise (sd 0.08) is close to what a linear autoregression represents exactly, and the linear RMSE (about 0.094–0.098) is already near that noise floor. There is little nonlinear structure for recurrence to exploit.
- **Vanishing gradients through the window.** The recurrent matrix W starts with spectral radius about 0.37 and ends training at about 0.37, so a gradient signal passed back through 11 recurrent steps is shrunk by a factor on the order of 0.37^11 (before the tanh derivative). The earliest inputs in each 12-step window therefore receive almost no gradient. W's spectral radius barely changes (about 0.37 before and after training), although its entries do change appreciably, so the gradient path through the window stays short. The full-training-set gradient norm falls from about 3.21 at initialization to about 0.018 after training while the training MSE (standardized units) falls from about 1.80 to about 0.030 — training has largely stalled at a solution far from the linear one, rather than overfitting.
- **Undertraining with plain SGD.** The validation-only sensitivity sweep shows the result is an optimization/initialization artifact, not a property of RNNs: raising the learning rate to 0.05 or 0.15 improves validation RMSE to about 0.114 or 0.109, and initializing W with sd=0.35 or 0.5 (a larger spectral radius, so gradients survive the window) improves it to about 0.107 or 0.099 — close to, but still not better than, the linear model's 0.098. Changing only the seed (1, 2, 3) gives validation RMSE about 0.126–0.130, so the original result is typical of its configuration, not an unlucky seed.
- **Truncated context.** Each window sees only 12 steps and the hidden state is reset to zero (truncated backpropagation through time), while the slow sinusoid has a period of about 273 steps; a 12-step window covers about 4% of that cycle. Adjacent windows also overlap in 11 of 12 inputs, so the 240 validation/test errors are strongly correlated and the effective sample size is far below 240: the roughly 1.5% gap to persistence is well within that noise.

The lesson is the evaluation discipline, not "RNNs don't work": keep honest baselines (persistence and linear AR(12) here), report the margin when the headline model loses, and diagnose optimization (learning rate, initialization scale, gradient magnitude) before concluding anything about the model family. The sweep is scored on validation data only; selecting a configuration by test RMSE would leak the test set.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: sequence_project.py matched its reference output apart from environment lines or floating-point rounding. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook chapter_27.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Running sequence_project.py rewrites these tracked files with freshly computed values: sequence_results.npz. Treat them as outputs, not inputs.
- The 240 test errors come from overlapping windows (each shares 11 of its 12 steps with the next), so they are not independent; a naive standard error would be far too small.
- The seed sweep changes the initialisation and the shuffling together; the data seed stays fixed. main() trains nine networks, so it takes several times longer than a single training run.
