# SPDX-License-Identifier: MIT
## @file env_probe.py
# @brief AI from the Ground Up - Chapter 2.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import sys
print(sys.executable)
print("Virtual environment:", sys.prefix != sys.base_prefix)
try:
    import numpy
    print("NumPy:", numpy.__version__)
except ModuleNotFoundError as exc:
    if exc.name != "numpy":
        raise
    print("NumPy is not installed in this environment.")
