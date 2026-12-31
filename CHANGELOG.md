# Changelog

All notable changes to AI Skills by Job are recorded here.

## [1.2.0] - 2026-12-31

### Added
- Claude Code plugin and marketplace manifests in `.claude-plugin/`. The plugin manifest lists the 12 category folders so all 100 nested skills load.
- `scripts/validate.py`, a validator for the skill format, frontmatter, links, content rules, site data, plugin manifests and eval files.
- GitHub Actions workflow `.github/workflows/validate.yml` that runs the validator and the eval file checker on every push and pull request.
- `CONTRIBUTING.md` with the skill format, content rules and checks.
- `evals/` with test cases for 12 skills across the 12 categories, a skill-selection prompt set, and `scripts/check_evals.py` to check the eval files.
- `scripts/package_release.py`, which builds one zip per skill for upload to Claude.ai, plus a zip of the full library, into `release-zips/` (not committed).
- An Install Options section and a Compatibility table in the README.
- A redesigned footer on the README and the showcase site, with links to the site sections and repository files, the author link and the version (commit `83d5606`).
- `CHANGELOG.md`.

### Changed
- Every `SKILL.md` now has `license: MIT` and `metadata.version` in its frontmatter. Names and descriptions are unchanged.
- Every `SKILL.md` ends with a link to its `example.md`.
- 40 skills have a `Related skills` line linking to skills that overlap, with a note on when to use each.
- To stay within the 450-word limit after these additions, a few short phrases were trimmed in 13 skills. No instructions were removed.
- The validator allows one phrase in `LAUNCH-CHECKLIST.md` that mentions a banned word only to rule it out.

## [1.1.0] - 2026-12-31

### Changed
- All 100 skills rewritten to expert level with sharper "Use when" triggers, decision rules in the steps, exact output formats and richer examples (commit `a28a35d`). Skill names and folders stayed the same.

## [1.0.0] - 2026-12-31

### Added
- Initial release: 100 original AI skills in 12 job categories, each with `SKILL.md` and `example.md`.
- README, CATEGORIES.md, category pages, MIT license, banner and demo GIF.
- GitHub Pages showcase site in `docs/`.
