---
name: theme-extractor-from-notes
description: "Groups messy interview transcripts, survey responses or feedback notes into clear themes supported by exact quotes and counts, separating strong patterns from isolated comments. Use when synthesising qualitative feedback after interviews, surveys, workshops or customer conversations."
license: MIT
metadata:
  version: "1.0.0"
---

# Theme Extractor from Notes

## When to use
- You have notes from several interviews or many survey comments to make sense of.
- A team needs themes backed by evidence rather than impressions.
- Feedback is mixed and you need to see which issues come up most.

## Inputs to ask for
1. The notes, transcripts or responses.
2. The research question or purpose.
3. How many participants or responses there are.
4. Any grouping you already suspect.

## Steps
1. Read all notes before grouping, and note the number of participants or responses.
2. Mark meaningful statements related to the research question.
3. Group similar statements into candidate themes.
4. Name themes with short descriptive phrases.
5. Count how many participants or responses mention each theme.
6. Select exact quotes that represent each theme.
7. Separate themes mentioned by many from isolated comments worth noting.
8. Note contradictions and limits.

## Output format
Return a Markdown synthesis with:
- `### Overview` (sources analysed and main pattern)
- `### Themes` table: `Theme | Mentions | Example Quote`
- `### Isolated Comments` (bullets)
- `### Contradictions` (bullets, or "None")
- `### Limits` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Themes are supported by exact quotes.
- [ ] Counts reflect participants or responses.
- [ ] Isolated comments are kept separate.
- [ ] Contradictions are noted.

## Avoid
- Creating themes that are not supported by the notes.
- Paraphrasing quotes in quotation marks.
- Treating counts from small samples as general conclusions.
- Dropping comments that do not fit expectations.
- Missing details (theme extractor from notes): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
Related skills: [Customer Review Miner](../customer-review-miner/SKILL.md) (for pasted customer reviews).
