---
name: executive-summary-condenser
description: "Condenses a long report, proposal, or research document into a structured one-page executive summary highlighting key findings and recommended actions. Use when a busy decision-maker needs the core takeaway in two minutes."
---

# Executive Summary Condenser

## When to use
- You finished a 10-page report and need a crisp top-of-document summary.
- A manager or client asked for the bottom line before reading full attachments.
- You want to make sure your recommendation is clear instead of buried on page 8.

## Inputs to ask for
1. The full text or detailed notes of the document to condense.
2. Who the decision-maker is (client, manager, board, or project lead).
3. What decision or action you need from them.

## Steps
1. Identify the single core conclusion or recommendation first.
2. Extract the 3 to 4 strongest supporting facts, numbers, or findings directly from the source.
3. Summarize key risks, trade-offs, or costs transparently in 2 to 3 bullets.
4. State the concrete next step, timeline, and decision required.
5. Cut background history that the reader already knows.
6. Check that every claim in the summary is directly backed by the source text.

## Output format
Return a Markdown one-page summary with:
- `### Bottom Line` (2 to 3 sentences)
- `### Key Findings` (3 to 4 bullets with facts from the source)
- `### Trade-Offs & Risks` (2 to 3 bullets)
- `### Recommended Next Step` (clear action and owner/timeline)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Bottom line appears in the first paragraph, not the end.
- [ ] All numbers and facts come strictly from the provided source.
- [ ] Trade-offs or costs are not hidden.
- [ ] Recommended decision or next step is unmistakable.

## Avoid
- Summarizing chronologically ('First the report examined...') instead of leading with conclusions.
- Adding external facts or assumptions not present in the source.
- Exceeding one page when brevity is the whole point.
