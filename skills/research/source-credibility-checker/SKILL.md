---
name: source-credibility-checker
description: "Evaluates a pasted article, statistic, report or claim for source authority, recency, evidence, possible bias and missing context, and suggests how to verify it with primary sources. Use when fact-checking material before citing it in an article, report, lesson or presentation."
license: MIT
metadata:
  version: "1.0.0"
---

# Source Credibility Checker

## When to use
- A statistic or claim looks useful but its origin is unclear.
- You need to decide whether a source is reliable enough to cite.
- An article makes strong claims and you want to check its evidence.

## Inputs to ask for
1. The source text, link or claim.
2. Who published it, when, and where it appeared.
3. How you plan to use it.
4. Any related sources you already have.

## Steps
1. Identify the original source of the claim, and note if the material is reporting someone else's work.
2. Check who published it and their expertise or interest in the topic.
3. Check the date and whether newer information may exist.
4. Look at the evidence: data, methods, sample size and citations.
5. Consider possible bias, such as commercial or political interests.
6. Look for missing context, such as unclear definitions or selective comparisons.
7. Rate credibility for the intended use, with reasons.
8. Suggest verification steps, such as finding the primary study or official data.

## Output format
Return a Markdown check with:
- `### Source Summary` (2 sentences)
- `### Credibility Checks` table: `Check | Finding | Concern Level`
- `### Credibility Rating` (Strong, Moderate or Weak, with reason)
- `### How to Verify` (bullets)
Target length: 200 to 400 words.

## Quality checklist
- [ ] The original source of the claim is identified or marked unknown.
- [ ] Each check gives a finding based on the material.
- [ ] The rating is explained.
- [ ] Verification steps point to primary sources.

## Avoid
- Judging credibility only by how professional a site looks.
- Claiming a source is false without evidence.
- Ignoring dates on topics that change quickly.
- Treating popularity as proof of accuracy.
- Missing details (source credibility checker): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
