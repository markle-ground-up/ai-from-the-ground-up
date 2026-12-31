# Draft 5.4 local validation (30 December 2026)

Linux, CPython 3.12.16, not the book target version. The full platform checker ran 62 programs: 58 exact matches, two environment/rounding differences, two narrow expected benchmark/candidate differences, zero unexpected output differences, zero failed runs; Chapter 25 was skipped (separate environments). 46 unit-test suites, 203 tests passed. The six advanced-study tests were run separately and passed (209 total tests across the two runs). See review/draft5_4 for raw records. The intentional fixture-level guidance failure is correctly reported, distinct from a failed unit test.

The historical author Windows and RP2040 measurements are unchanged. No new hardware test, sketch compile, macOS test, target Python 3.14.11 repeat, hosted notebook or live LLM test was performed in this revision. No Doxygen build was executed for the newly added code.
