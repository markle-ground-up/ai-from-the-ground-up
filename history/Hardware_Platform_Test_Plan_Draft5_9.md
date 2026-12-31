# Outstanding platform tests — Draft 5.9 / companion v5.13
30 December 2026

Windows 11 and four physical RP2040 sketches (including revised FreeRTOS) have author-reported prior functional results; do not repeat these simply to update the version number. The attached earlier test worksheet is historical; extract **companion v5.13** for new testing.

1. If macOS is available, run the documented Part A workflow in a fresh Python 3.14.11 environment. Record OS, Python and package versions, run the platform checker, and send platform_check_report.csv plus any unexpected difference logs.
2. Hosted notebook checks: record platform, actual runtime and package versions; run the selected existing notebooks, capture output differences, and distinguish untested configurations.
3. Optional live local-model and GPU checks: record environment and actual evaluation evidence; do not treat simulated or fixture output as live-model performance.
4. Optional board timing and stress checks: use the existing sketches, a normal supported clock setting and no external motors/peripherals. Save raw serial logs and describe tested conditions. Prior functional results do not establish worst-case latency or stress performance.

The prior editable worksheet is retained separately; no fresh hardware or platform-test claims are made here.
