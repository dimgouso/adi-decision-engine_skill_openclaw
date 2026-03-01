# Publish Checklist

This repository is prepared for publication, but not yet published.

## Branding and presentation

- [x] OpenClaw skill bundle isolated under `adi-decision-engine/`
- [x] `SKILL.md` frontmatter tuned for search and trigger quality
- [x] `agents/openai.yaml` includes display name, short description, default prompt, icons, and brand color
- [x] Bundled brand assets exist in `adi-decision-engine/assets/`
- [x] Root README has polished presentation and positioning
- [x] Hero graphic exists in `docs/images/`

## Runtime and examples

- [x] `run_adi.py` validates and executes requests
- [x] `validate_request.py` validates requests with useful feedback
- [x] `normalize_problem.py` produces request skeletons for freeform briefs
- [x] Five polished example requests are bundled
- [x] Local smoke execution passed on multiple example files
- [x] Local smoke test suite added under `tests/`
- [x] GitHub Actions workflow prepared under `.github/workflows/`

## Repository metadata

- [x] `LICENSE` present
- [x] `CITATION.cff` present
- [x] Suggested GitHub topics listed in `docs/github_topics.txt`
- [ ] Final GitHub repository URL confirmed and written everywhere
- [ ] Optional release badges updated once CI/release pipeline exists

## Pre-publish tasks

- [ ] Replace placeholder repository URL in `README.md` and `CITATION.cff` if needed
- [ ] Optionally add a CI workflow for script smoke tests
- [x] CI workflow for script smoke tests is already included
- [ ] Optionally run ClawHub validation locally before first publish
- [ ] Optionally initialize local git history if this directory will become the final repo root

## Publish hold

Current status: intentionally not published to GitHub or ClawHub yet.
