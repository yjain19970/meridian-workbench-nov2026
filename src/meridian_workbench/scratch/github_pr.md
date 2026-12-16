## Problem

Parse functions and the case-ID contract accepted digits from other scripts. `parse_units("١٢")` returned 12 and `parse_amount("١٩.٩٩")` returned 19.99. A date in those digits was refused, but with the wrong reason.

## Change

`\d` is now `[0-9]` in the three parsing patterns and the three contract patterns. A refusal from the model now ends after one call (it used to trigger a pointless repair call). Nothing else in the logic changed.

## Evidence

Before the fix, 7 of the 8 new regression checks failed: 5 with DID NOT RAISE, 1 with a wrong-reason message (the date) and 1 with an assertion on the loader. After: `154 passed, 1 xfailed`, mypy clean on 51 files, ruff clean. `scratch/prove.py`: the three output fingerprints are the same as before. The recorded evaluation is unchanged.

## Affected checks

New: tests/test_regressions.py, tests/test_model_boundary.py, tests/test_reconcile.py, tests/test_properties.py, tests/test_capability.py, .github/workflows/ci.yml.

Changed: tests/test_parsing.py (now parametrize), tests/conftest.py (no_network, cases_file). No output file changed. Live mode only: a refusal now takes 1 call, not 2.