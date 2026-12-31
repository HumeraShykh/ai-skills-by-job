---
name: vendor-comparison-scorecard
description: "Builds a weighted comparison table to evaluate 2 to 5 software tools, freelancers, or service providers objectively. Use when evaluating options before signing a contract or choosing a tool when options feel hard to compare."
---

# Vendor Comparison Scorecard

## When to use
- You are choosing between 3 software tools or agencies and want a fair, structured decision.
- Your team keeps debating features without agreeing on what matters most.
- You need a clean scorecard you can paste straight into a spreadsheet or proposal.

## Inputs to ask for
1. What you are buying or hiring (category and main use case).
2. Names of the 2 to 5 vendors/options you are comparing (and any known facts about each).
3. Your top 5 to 6 decision criteria (such as price, ease of use, support, or integrations).
4. Any hard deal-breakers (budget ceiling, required integration, or location).

## Steps
1. List any hard pass/fail deal-breakers first so disqualified options are caught immediately.
2. Assign percentage weights totaling 100% across the 5 to 6 criteria based on the user's priorities.
3. Define a clear 1-to-5 scoring rubric so scores are consistent rather than arbitrary.
4. Populate the scorecard table strictly with facts provided by the user—mark unknown cells as `[Verify]` instead of guessing current vendor specs.
5. Show the weighted score formula clearly so the user can finish scoring in Excel or Sheets.
6. List 3 smart verification questions to ask the top two finalists before deciding.

## Output format
Return a Markdown scorecard with:
- `### Hard Deal-Breakers` (bulleted list)
- `### Weighted Scorecard` table with columns: `Criterion | Weight | Option A | Option B | Option C`
- `### Scoring Guide (1–5)` (3 concise anchor points)
- `### Questions for Finalists` (3 bullets)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Criteria weights sum cleanly to 100%.
- [ ] Unknown vendor facts are marked `[Verify]` rather than invented.
- [ ] Deal-breakers are separated from weighted preferences.
- [ ] Finalist questions target real hidden risks (onboarding, cancellation, hidden fees).

## Avoid
- Inventing current pricing or feature availability from outdated assumptions.
- Giving every criterion equal weight when budget or reliability clearly matters more.
- Including 20 minor criteria that hide the main trade-off.
