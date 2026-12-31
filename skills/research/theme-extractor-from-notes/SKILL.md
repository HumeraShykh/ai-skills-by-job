---
name: theme-extractor-from-notes
description: "Groups messy interview transcripts, survey responses, or customer feedback notes into clear themes backed by exact evidence and counts. Use when synthesizing qualitative feedback so patterns stand out cleanly."
---

# Theme Extractor from Notes

## When to use
- You have 15 pages of interview notes or open-ended survey replies and need to see what keeps repeating.
- You want to present customer feedback to a team without cherry-picking one vocal comment.
- You need themes tied back to exact quotes so colleagues trust the synthesis.

## Inputs to ask for
1. The raw notes, survey responses, or interview excerpts (labeled by participant or row if available).
2. Your main question or decision you are trying to inform.
3. Maximum number of themes to group into (default: 4 to 6).

## Steps
1. Read every entry carefully and tag recurring pain points, requests, or positive observations.
2. Cluster related tags into 4 to 6 mutually distinct themes with plain, descriptive titles.
3. Count how many distinct participants or entries mention each theme (never estimate—count strictly from the text).
4. Pull 1 or 2 exact short verbatim quotes per theme as supporting evidence.
5. Note any minority or outlier feedback that contradicts the main themes so nuance is not lost.
6. Suggest 2 to 3 practical follow-up actions grounded directly in the top themes.

## Output format
Return a Markdown synthesis with:
- `### Overview` (total entries analyzed + 2-sentence headline takeaway)
- `### Key Themes` table with columns: `Theme | Mentions | Summary | Sample Verbatim Quote`
- `### Notable Outliers` (1 to 2 bullets)
- `### Suggested Next Steps` (2 to 3 bullets)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Mention counts match the actual input entries accurately.
- [ ] Every theme is supported by a real verbatim quote from the notes.
- [ ] Minority viewpoints or caveats are preserved.
- [ ] No quotes or counts are fabricated.

## Avoid
- Combining unrelated issues into a vague theme like 'General Feedback'.
- Treating one dramatic quote as a widespread pattern.
- Rewriting participant quotes while presenting them in quotation marks.
