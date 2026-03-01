# Local Verification

This repository is not published yet, but it is set up to support repeatable local verification.

## What gets checked

- Python syntax for the bundled helper scripts
- request validation against the upstream ADI schema
- full ADI execution on bundled examples
- normalization of freeform decision briefs

## Recommended commands

```bash
python3 -m py_compile adi-decision-engine/scripts/*.py
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Runtime dependency

The smoke tests require the upstream `adi-decision` runtime to be installed locally or reachable through the `adi` CLI.

Example installation path:

```bash
pip install "git+https://github.com/dimgouso/adi-decision.git"
```

## Notes

- The GitHub Actions workflow in `.github/workflows/skill-ci.yml` mirrors the same smoke checks.
- The tests are intentionally lightweight and target bundle integrity rather than exhaustive upstream ADI correctness.
