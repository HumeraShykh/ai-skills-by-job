---
name: executive-summary-condenser
description: "Condenses a long report, proposal or research document into a one-page executive summary with the purpose, key findings, recommendations, decisions needed and risks, keeping the source's meaning and figures. Use when a busy decision-maker needs the core message quickly or a long document needs a front-page summary."
license: MIT
metadata:
  version: "1.0.0"
---

# Executive Summary Condenser

## When to use
- A long report or proposal will be read by decision-makers with limited time.
- A document needs a summary page that stands on its own.
- Stakeholders ask for the key points and decisions without reading every section.

## Inputs to ask for
1. The full document or its main sections.
2. The audience and the decision they need to make.
3. Length limit, if any.
4. Points the author considers most important.

## Steps
1. Identify the document's purpose and the decision or action it asks for.
2. List the main findings, keeping the source's figures exactly and noting where they come from.
3. Separate findings from recommendations, and link each recommendation to the finding that supports it.
4. Note decisions needed, owners and deadlines only if the document states them.
5. Include key risks, limitations or assumptions that could change the decision.
6. Write for a reader who will not read the full document: plain language, short paragraphs, no unexplained acronyms.
7. Keep the summary within one page or the stated limit, cutting background before cutting findings.
8. Check the summary against the source for accuracy and missing caveats.

## Output format
Return a Markdown summary with:
- `### Purpose` (1 to 2 sentences)
- `### Key Findings` (3 to 5 bullets)
- `### Recommendations` (numbered, each tied to a finding)
- `### Decisions Needed` (bullets, or "None stated")
- `### Risks and Limitations` (bullets)
Target length: 200 to 400 words.

## Quality checklist
- [ ] The purpose and decision are clear in the opening.
- [ ] Figures match the source exactly.
- [ ] Recommendations are linked to findings.
- [ ] Risks and limitations are included.
- [ ] The summary fits one page or the stated limit.

## Avoid
- Adding conclusions or figures that are not in the source.
- Copying long passages instead of condensing them.
- Dropping caveats that change how findings should be read.
- Using internal jargon the audience may not know.
- Missing details (executive summary condenser): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
