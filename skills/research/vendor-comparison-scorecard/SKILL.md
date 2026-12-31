---
name: vendor-comparison-scorecard
description: "Builds a weighted comparison table to evaluate two to five software tools, freelancers or service providers against agreed criteria, using supplied facts and marking gaps. Use when choosing a tool, supplier or contractor and the options are hard to compare fairly."
license: MIT
metadata:
  version: "1.0.0"
---

# Vendor Comparison Scorecard

## When to use
- You need to choose between several vendors, tools or freelancers.
- A decision is being driven by one factor, such as price, and other factors need weighing.
- A team needs a transparent record of how a choice was made.

## Inputs to ask for
1. The options being compared.
2. The criteria that matter and their relative importance.
3. Known facts about each option, such as price, features, availability or references.
4. Must-have requirements.

## Steps
1. List must-have requirements and mark options that fail them.
2. Choose five to eight criteria and assign weights that add up to 100.
3. Define a simple scoring scale, such as 1 to 5, with meaning for low and high scores.
4. Score each option using supplied facts only, and mark missing information as Unknown.
5. Calculate weighted scores and totals.
6. Check sensitivity: see whether changing a weight would change the leader.
7. Summarise strengths, weaknesses and open questions for the top options.
8. Recommend next steps, such as trials or reference checks, without deciding beyond the evidence.

## Output format
Return a Markdown scorecard with:
- `### Must-Have Check` table: `Option | Meets Must-Haves | Notes`
- `### Weighted Scores` table: criteria and weights as rows, options as columns, totals at bottom
- `### Summary` (strengths, weaknesses, open questions for top options)
- `### Next Steps` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Weights add up to 100.
- [ ] Scores are based on supplied facts.
- [ ] Unknown information is marked.
- [ ] Must-have failures are identified.

## Avoid
- Scoring options on information that was not provided.
- Choosing criteria after seeing which option would win.
- Treating small score differences as decisive.
- Ignoring must-have requirements.
- Missing details (vendor comparison scorecard): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
