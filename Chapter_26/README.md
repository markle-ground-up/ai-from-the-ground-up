# AI from the Ground Up — Chapter 26

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Convolutional neural networks

Use an isolated Python 3.14.11 environment. From the extracted folder, install dependencies with `python -m pip install -r requirements.txt`. Run `python cnn_project.py`. To check the implementation, run `python -m unittest test_project.py`. See reference_run.txt and test_results.txt for recorded runs. The notebook runs the same implementation; use a Jupyter kernel from the same environment (install ipykernel if needed).

## Offline simulator
Open `convolution_simulator.html` in a browser. No network connection or server is needed. JavaScript syntax was checked; live interaction was not independently tested.

Original educational example developed for this book, using the documented public libraries and datasets identified in the chapter.

## Reading the result: one test image ahead of the MLP

On the same split as Chapter 25, this CNN gets 348/360 validation and 345/360 test images correct, against the Chapter 25 MLP's 346/360 and 344/360 — margins of two validation images and one test image. The program prints the counts, the margin, approximate 95% Wilson intervals (CNN test about 0.932–0.975, MLP about 0.929–0.972, overlapping almost completely), and a seed check: retraining with seeds 1–3 moves validation correct-counts by several images, more than the CNN–MLP margin. So this run demonstrates the mechanics of convolution and its shared-weight gradient; it does not by itself show that convolution helped. Evidence for that would need a comparison designed for the question — for example accuracy on shifted copies of the images, where weight sharing should matter, averaged over seeds — rather than a one-image gap on a single split. Note also that 2,880 of the 2,970 parameters sit in the position-specific dense head, so most of this network is not translation-invariant.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: cnn_project.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook chapter_26.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Running cnn_project.py rewrites these tracked files with freshly computed values: trained_weights.npz. Treat them as outputs, not inputs.
- The dense output layer holds 2,890 of the network's 2,970 parameters (97 %), and there is no pooling, so most of the network is not translation-invariant; the convolution shares only its 80 filter parameters across positions.
- The seed check changes the weight initialisation and the training-batch order together, so it shows their combined effect on the validation count (343, 345 and 342 for seeds 1–3).
