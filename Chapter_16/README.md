# Chapter 16: Support Vector Machines and Naive Bayes

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python svm_bayes_project.py` in this directory. Run `python -m unittest discover -v` for automated checks. Open the notebook in Jupyter or VS Code in the same folder. Record your software versions. Reference outputs use the pinned versions listed in requirements.txt.
Data: scikit-learn bundled load_digits() dataset; same benchmark split as Chapter 15.

## Reading the selection: an exact tie, broken by simplicity

Validation accuracy does not pick a winner here: the linear SVM and the RBF SVM with C=10 each get 357/360 validation images correct, and the RBF SVM with C=1 gets 356/360, so the top three span a single image. The program prints the counts and the tie, and selects the linear SVM on the stated secondary criterion of simplicity — a linear boundary is simpler and cheaper to inspect than an RBF kernel machine — not because it scored higher and not because it happens to be listed first; the tie-break rule is explicit in the code (`choose_best`) and tested under shuffled row orders. The honest conclusion is "indistinguishable on 360 validation images", with Gaussian naive Bayes (289/360) the only clearly worse model. The selected model's test result is 351/360 (approximate 95% Wilson interval 0.953–0.987); since this is the same test split as Chapter 15, cross-chapter gaps of a couple of images (for example 351 vs the forest's 349) are not evidence that one model family beats another.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
