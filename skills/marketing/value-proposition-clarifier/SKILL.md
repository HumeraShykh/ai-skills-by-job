---
name: value-proposition-clarifier
description: "Sharpens what a product or service does, who it helps, the problem it solves and how it differs from common alternatives, producing clear statements, a homepage headline and supporting points. Use when a homepage headline, bio or elevator pitch sounds vague, generic or full of jargon."
license: MIT
metadata:
  version: "1.0.0"
---

# Value Proposition Clarifier

## When to use
- Visitors cannot tell quickly what you offer and who it is for.
- Your pitch sounds similar to competitors or relies on buzzwords.
- You are preparing a homepage, profile or pitch and need a clear core message.

## Inputs to ask for
1. What you offer and how it works.
2. Who it is for and the problem it solves.
3. Alternatives customers use instead.
4. Current headline or pitch, and proof you can mention.

## Steps
1. Identify the customer and the problem in their words.
2. Describe what the offer does in concrete terms, avoiding vague claims.
3. Compare with alternatives customers actually use, including doing nothing.
4. Find the difference that matters most to the customer, supported by facts.
5. Write a one-sentence value proposition: who it helps, what it helps them do, and how. Also write the structured statement: For, Who, product or service, That, Unlike.
6. Draft three homepage headline options with distinct angles: outcome-focused, problem-focused and direct-category, each with a supporting sentence.
7. Add three supporting points with proof where available.
8. Flag claims that need evidence. Add an optional two-sentence spoken pitch when it helps.

## Output format
Return a Markdown message set with:
- `### Value Proposition` (1 sentence)
- `### Core Value Statement` (For / Who / product or service / That / Unlike)
- `### Headline Options` (3 bullets with distinct angles, each with a supporting sentence)
- `### Supporting Points` (3 bullets)
- `### Spoken Pitch` (optional, 2 sentences)
- `### Claims to Check` (bullets, or "None")
Target length: 200 to 400 words.

## Quality checklist
- [ ] The value proposition names the customer and the benefit.
- [ ] Wording is concrete and free of jargon.
- [ ] The difference is supported by supplied facts.
- [ ] Claims needing evidence are flagged.

## Avoid
- Using vague buzzwords instead of concrete details.
- Claiming to be the best or leading without proof.
- Writing for everyone instead of a clear customer.
- Describing features without the customer benefit.
- Missing details (value proposition clarifier): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
