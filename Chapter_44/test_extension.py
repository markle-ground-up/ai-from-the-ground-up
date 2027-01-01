# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 44.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import schedule, TASKS
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: total.
    def test_total(self):
        f, p = schedule(TASKS); self.assertEqual(f["Report"], 10); self.assertNotIn("Tests", p)
    ## @brief Test: tests slack.
    def test_tests_slack(self):
        f, _ = schedule(TASKS); self.assertEqual(f["Tests"], 5)
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): schedule({'a':(1,['b']),'b':(1,['a'])})
        with self.assertRaises(ValueError): schedule({'a':(1,['missing'])})
        with self.assertRaises(ValueError): schedule({'a':(-1,[])})
if __name__ == "__main__": unittest.main()
