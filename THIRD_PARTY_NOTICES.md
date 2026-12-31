# Third-party notices and provenance status
AI from the Ground Up | Companion Release 1.0

This notice lists the third-party software and material the companion relies on. It is not a license to any third-party material. Attribution does not supersede third-party authorship, copyright, license conditions, or permissions. The companion's own licenses are in LICENSE (MIT, code) and LICENSE-CONTENT (CC BY-NC 4.0, other material); they do not apply to third-party material.

## External dependencies (not bundled)
The code uses the Python standard library, NumPy, pandas, scikit-learn, Matplotlib, seaborn, threadpoolctl, SciPy (through scientific dependencies), Jupyter/IPython tooling (including ipykernel), and in optional examples PyTorch and TensorFlow. Requirements files identify the intended versions. These external packages must be obtained and used under their own terms. Their executable distributions and license texts are not included in this companion. Refer to the exact installed versions' upstream license notices before public distribution, including transitive dependencies.

The Arduino examples require the Earle Philhower Arduino-Pico core and, for a queue demonstration, its FreeRTOS support. The board/core and FreeRTOS distributions are not bundled. The sketches include platform headers but do not replace upstream notices.

## Educational examples, data and references
Original synthetic examples and datasets are identified in their chapter READMEs and source files. External datasets loaded by a library (including scikit-learn's example datasets) remain subject to their own source and distribution terms. Source-specific origin, version, rights and permission must be checked before public redistribution. Textbook references and cited works do not themselves convey permission to copy protected content.

The existing source file notices have not been removed. No explicit third-party authorship or license labels were identified in the scanned companion executable code and notebook content; this is not proof of originality or permission. The private source registry and author-supplied material must be reconciled as part of final rights review. For each confirmed adapted external file, record creator, exact source/version, license, required notice and modifications here or in a file-specific notice.

## Manuscript source archive
The separate editable source package bundles DejaVu fonts and includes their original fonts/LICENSE.txt. That notice is preserved unchanged; do not replace it with the book project attribution. Manuscript source-build assets are not part of this companion.

## License decision
On 30 December 2026 Brian A. Markle selected the MIT License for the companion source code and CC BY-NC 4.0 for its other material (see README.md, LICENSE and LICENSE-CONTENT). If source-specific review identifies third-party material, record it here with its own license and notices; the companion licenses do not cover it.
