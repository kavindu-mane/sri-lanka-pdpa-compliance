# Contributing

Corrections, law updates, better templates and scanner fixes are all welcome. For a small fix, open a pull request. For a larger change, open an issue first so we can agree on the approach.

## Never include personal data

Do not put real personal data, client names, secrets or unmasked audit output in issues, pull requests or examples. Use made-up values.

## Changing what the skill says about the law

1. Link the official source: the Act, a gazette, or a [Data Protection Authority](https://www.dpa.gov.lk/guidelines) publication. News articles and law firm blogs are useful leads, but not enough on their own.
2. Give the section number and use the right label: `LAW`, `DRAFT`, `PENDING` or `GOOD`. Never present a draft as binding.
3. Update `references/law-status.md` first, then the label table in `SKILL.md`, then the affected references and templates. Search for `DRAFT` and `PENDING` to find them.
4. Change a "checked" date only if you rechecked the official pages that day. Add a line to the change log in `law-status.md`.

## Changing the skill or scanner

- Write in plain English. Keep `SKILL.md` short and put detail in `references/`.
- Keep it usable in any AI coding tool, without instructions that only work in one.
- Keep control IDs such as `SEC-4` stable, because existing audit reports refer to them.
- The scanner must stay read-only, use only the Python standard library, and never print values that look like personal data or secrets.

## Check your change

From the repository root:

```bash
python3 -m unittest discover tests
claude plugin validate .
python3 -I skills/sri-lanka-pdpa-compliance/scripts/pdpa_scan.py /path/to/a/project
```

Add a test in `tests/` when you change a scanner rule. Pull requests run the tests and the plugin validation automatically.

To try the skill in Claude Code without installing it:

```bash
claude --plugin-dir .
```

## Pull requests

1. Fork the repository and create a branch.
2. Keep each pull request to one topic.
3. Add a line under `Unreleased` in [CHANGELOG.md](CHANGELOG.md).
4. Say what changed, why, and how you checked it.

### Titles and commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/): `type: short description`. Pull requests are squashed into one commit that uses the pull request title, so the title is checked automatically.

| Type | Use for |
|---|---|
| `feat` | New guidance, control, template or scanner rule |
| `fix` | Correcting wrong guidance or a scanner bug |
| `docs` | README and other project documents |
| `test`, `ci`, `chore`, `refactor` | Tests, automation, upkeep and restructuring |

Add `!` for a breaking change, such as `feat!: rename scanner options`. `perf`, `build`, `style` and `revert` are also accepted.

Contributions are released under the [MIT License](LICENSE).

## Versioning

This project uses [Semantic Versioning](https://semver.org/):

| Change | Example | Version |
|---|---|---|
| Breaks existing use | Renaming the skill, changing the meaning of a control ID, changing scanner options or JSON output | Major |
| Adds or updates guidance | A Part of the Act comes into force, a new control, template or scanner rule | Minor |
| Corrects without changing scope | Typo, broken link, contact detail, scanner false positive | Patch |

## Releasing (maintainer)

The version lives only in `.claude-plugin/plugin.json`. Claude Code users receive an update only when that number changes.

In the pull request to release:

1. Update the version in `plugin.json`.
2. In `CHANGELOG.md`, move the `Unreleased` entries under the new version and date, and update the links at the bottom.

When it is merged to `main`, GitHub Actions runs the checks, creates the tag and publishes a release with that changelog section. Merges that do not change the version do not create a release.
