# Changelog

All notable changes to this project are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.1.0] - 2026-12-09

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
- Plugin manifest and marketplace file for installing with `/plugin`, and a plain placeholder icon at `.claude-plugin/icon.png`.
- `tests/check_skills.py`: checks skill format and key-shaped strings.
- Trial notes in `docs/trial.md`, including a re-run of `error-tracking`.
- README with badges, install steps, an example and a skill table.
- SECURITY.md, CODE_OF_CONDUCT.md, CONTRIBUTING.md, issue templates and a pull request template.

### Changed

- `error-tracking`: the error screen never claims the team was notified. That line appears only when a DSN or project key is set.
- `launch-post`: the Reddit, X and LinkedIn limits are marked unverified, from third-party summaries.

[Unreleased]: https://github.com/SHARAJ379/Launch-Kit/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/SHARAJ379/Launch-Kit/releases/tag/v0.1.0
