---
name: plain-english-rewriter
description: "Rewrites dense, jargon-heavy, or stiff paragraphs into clear, everyday English without losing factual accuracy. Use when simplifying policies, technical notes, reports, or emails for a general audience."
---

# Plain English Rewriter

## When to use
- A memo, help article, or explanation sounds overly corporate and hard to follow.
- Non-technical readers need to understand a complex process or update.
- Your sentences average 30+ words and bury the main point.

## Inputs to ask for
1. The original text to rewrite.
2. Who will read the final version (customers, students, staff, or executives).
3. Any exact terms or numbers that must stay unchanged.

## Steps
1. Read the source text carefully and list every factual point that must be preserved.
2. Replace corporate jargon, stiff phrasing, and passive constructions with direct verbs and everyday words.
3. Split long multi-clause sentences into shorter sentences averaging 12 to 18 words.
4. Put the main point or action first in each paragraph.
5. Verify that no original fact, rule, number, or caveat was dropped or distorted.
6. Summarize the top 3 readability improvements made.

## Output format
Return a Markdown response with:
- `### Plain-English Rewrite` (clean rewritten text)
- `### What Changed` (3 brief bullets showing key simplifications)
Target length: proportional to input, typically 160 to 350 words.

## Quality checklist
- [ ] Every original fact, date, and number is preserved accurately.
- [ ] Sentences are short, active, and easy to read aloud.
- [ ] No new claims or assumptions were added.
- [ ] Tone remains respectful, not dumbed-down or childish.

## Avoid
- Oversimplifying important conditions or exceptions until the meaning changes.
- Swapping one piece of jargon for another.
- Using a patronizing or overly casual slang tone.
