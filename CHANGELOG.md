# Changelog

Notable changes to this project. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). See [CONTRIBUTING.md](CONTRIBUTING.md#versioning) for what each number means here.

## [Unreleased]

## [1.0.2] - 2027-01-02

### Fixed

- Two dead links to the Data Protection Authority: the page showing which Parts are in force, and the 2025 amendment.

## [1.0.1] - 2027-01-01

### Security

- The scanner could print a secret when its line also matched another rule, such as a tracker. Lines containing a sensitive match are now hidden under every rule. If you shared output from 1.0.0, check it for secrets and rotate any you find.

### Added

- Scanner tests, automated pull request checks and automated releases.

## [1.0.0] - 2027-01-01

Law position checked on 1 January 2027.

### Added

- Skill covering audits, fixes, system design, legal pages, breach response, rights requests, vendors and maintenance.
- Templates for privacy notices, processor agreements, DPIAs, transfer assessments, breach notices and records.
- Read-only code scanner.
- Claude Code plugin packaging, and install steps for other AI coding tools.

[Unreleased]: https://github.com/kavindu-mane/sri-lanka-pdpa-compliance/compare/sri-lanka-pdpa-compliance--v1.0.2...HEAD
[1.0.2]: https://github.com/kavindu-mane/sri-lanka-pdpa-compliance/releases/tag/sri-lanka-pdpa-compliance--v1.0.2
[1.0.1]: https://github.com/kavindu-mane/sri-lanka-pdpa-compliance/releases/tag/sri-lanka-pdpa-compliance--v1.0.1
[1.0.0]: https://github.com/kavindu-mane/sri-lanka-pdpa-compliance/releases/tag/sri-lanka-pdpa-compliance--v1.0.0
