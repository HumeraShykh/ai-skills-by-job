# Contributing

Thank you for helping improve AI Skills by Job. This guide explains how to add or change a skill and how to check your work before opening a pull request.

## Ways to Contribute

- Report a problem with a skill, a broken link or an unclear instruction.
- Suggest an improvement to an existing skill.
- Propose a new skill for one of the 12 job categories.

## Repository Layout

```
skills/<category>/<skill-name>/
├── SKILL.md      instructions for the AI
└── example.md    one worked example with input and output
evals/            test prompts and checks (not loaded by agents)
scripts/          validator, eval file checker and release packaging
.claude-plugin/   Claude Code plugin and marketplace manifests
```

## SKILL.md Format

Every `SKILL.md` starts with this frontmatter:

```yaml
---
name: skill-name
description: "What the skill does. Use when ..."
license: MIT
metadata:
  version: "1.0.0"
---
```

Rules:

- `name` matches the folder name, uses lowercase letters, digits and single hyphens, and is at most 64 characters.
- `description` is a quoted string of at most 1,024 characters, says what the skill does and includes "Use when" to say when to use it.
- Only these frontmatter fields are used: `name`, `description`, `license`, `metadata`. Keep `metadata` as an indented block.
- The body uses these sections in this order: `## When to use` (3 bullets), `## Inputs to ask for` (1 to 5 items), `## Steps` (5 to 10 numbered steps), `## Output format`, `## Quality checklist` (4 to 6 items), `## Avoid` (3 to 5 bullets).
- After `## Avoid`, add the line `Example: [example.md](example.md)`. An optional `Related skills:` line may follow, linking only to skills that genuinely overlap and saying when to use each.
- `SKILL.md` is at most 450 words. `example.md` is 150 to 600 words and has `## Example input` and `## Example output`. The example output follows the headings in the skill's Output format.
- No questions in headings.

## Content Rules

- **Original writing only.** Do not copy, closely paraphrase or rename skills or prompts from other collections.
- **Honest content.** Do not invent metrics, users, clients or results. When information is missing, the skill should mark the gap with `[confirm ...]` instead of guessing.
- **Safe topics only.** No skills for legal, medical or financial advice, hacking, rule-breaking scraping, fake reviews, spam or impersonation.
- **Plain English.** No hype words and no promises of income, rankings or results.

## Adding a New Skill

1. Choose the category and a clear, descriptive folder name that is not already used.
2. Create `skills/<category>/<skill-name>/SKILL.md` and `example.md` in the format above.
3. Add the skill to the category `README.md` and to `CATEGORIES.md`.
4. If the skill overlaps with an existing skill, add related-skill links in both directions where the word limit allows.
5. Run the checks below.

## Changing an Existing Skill

- Keep the skill name and folder unchanged so links keep working.
- Increase `metadata.version` when the skill changes in a meaningful way.
- Keep the change focused and describe it in the pull request.

## Running the Checks

```bash
python3 scripts/validate.py .
python3 scripts/check_evals.py .
```

The validator uses only the Python standard library. It checks folder counts, frontmatter, names, descriptions, sections, item counts, word limits, duplicates, links, content rules, the site data, the plugin manifests and the eval files. The same checks run in GitHub Actions on every push and pull request.

If you change a `SKILL.md`, the copy stored in `docs/skills.json` must be updated too, because the showcase site reads it.

## Pull Request Checklist

- [ ] The validator passes.
- [ ] The skill is original and follows the content rules.
- [ ] The example output follows the skill's Output format.
- [ ] Index files and `docs/skills.json` are up to date.
- [ ] `CHANGELOG.md` has an entry for the change.
