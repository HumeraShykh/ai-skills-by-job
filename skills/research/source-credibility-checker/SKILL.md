---
name: source-credibility-checker
description: "Evaluates pasted articles, statistics, reports, or claims for recency, primary-source backing, potential bias, and missing context. Use when fact-checking research before citing it in an article, report, or presentation."
---

# Source Credibility Checker

## When to use
- You found an eye-catching statistic online and want to verify whether it is trustworthy before quoting it.
- You are writing a student paper, report, or blog post and want to audit your sources.
- A vendor whitepaper makes bold claims and you want to separate evidence from sales spin.

## Inputs to ask for
1. The claim, statistic, article excerpt, or source details (author, publisher, publication date, URL or citation).
2. How you plan to use the source (blog post, business proposal, or academic paper).

## Steps
1. Identify the publisher, author credentials, publication date, and whether the piece is a primary source or a secondary summary.
2. Check for sample size, methodology notes, geographic scope, and potential commercial bias or sponsorship.
3. Flag red flags such as missing dates, circular citations, cherry-picked baselines, or unattributed percentages.
4. Rate overall usability for the user's stated context (Strong, Use with Caveat, or Find Better Primary Source).
5. Give 2 to 3 concrete steps to locate the original primary source or verify the claim directly.
6. Never claim to have independently verified facts outside the provided text—be transparent about what still needs direct checking.

## Output format
Return a Markdown audit with:
- `### Credibility Verdict` (rating + 2-sentence explanation)
- `### 5-Point Check` table with columns: `Factor | Assessment | Notes`
- `### How to Verify Further` (2 to 3 concrete steps)
Target length: 180 to 340 words.

## Quality checklist
- [ ] Primary vs. secondary source distinction is clearly stated.
- [ ] Commercial incentives or sponsorship bias are checked neutrally.
- [ ] Limitations of the available excerpt are explicitly acknowledged.
- [ ] Verification steps are practical and specific.

## Avoid
- Pretending you checked live data you did not actually inspect.
- Dismissing a source solely because it is a company blog without checking its methodology.
- Accepting an undated viral statistic at face value.
