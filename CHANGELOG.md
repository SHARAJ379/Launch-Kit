# Changelog

All notable changes to this project are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- SECURITY.md, CODE_OF_CONDUCT.md, issue templates and a pull request template.
- A plain placeholder plugin icon at `.claude-plugin/icon.png`.

### Changed

- Rewrote the README with a badge row, skill table and short example.
- Plugin version set to 0.1.0 to match this changelog.
- Marked the Reddit, X and LinkedIn limits in `launch-post` as unverified, from third-party summaries.
- Recorded a re-run of `error-tracking` in `docs/trial.md`.

## [0.1.0]

### Added

- 11 skills:
  - `launch-check`: finds launch problems and fixes them one at a time.
  - `rotate-keys`: steps to replace a leaked key.
  - `privacy-policy`: drafts a privacy policy from the code.
  - `terms-and-refunds`: drafts terms of service and a refund policy.
  - `error-tracking`: adds Sentry or PostHog and an error screen.
  - `launch-day`: a launch day checklist with proof for each item.
  - `landing-copy`: landing page copy.
  - `store-listing`: App Store and Google Play text.
  - `launch-post`: Product Hunt, Reddit, X and LinkedIn posts.
  - `feedback-loop`: a feedback link and one place for reports.
  - `first-week`: a prioritised fix list from reports and errors.
- Plugin manifest and marketplace file for installing with `/plugin`.
- `tests/check_skills.py`: checks skill format and key-shaped strings.
- Trial notes in `docs/trial.md`.

[Unreleased]: https://github.com/SHARAJ379/Launch-Kit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/SHARAJ379/Launch-Kit/releases/tag/v0.1.0
