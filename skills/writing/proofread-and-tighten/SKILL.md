---
name: proofread-and-tighten
description: "Edits a finished draft for grammar, punctuation, repetition, weak phrasing, and wordiness while preserving the author's voice. Use when doing a final polish pass before sending an important email, essay, or article."
---

# Proofread and Tighten

## When to use
- You finished writing an article, proposal, or cover letter and want a clean copy-edit.
- Your draft feels slightly bloated and you want to trim 15 to 25 percent of the words.
- You want to see exactly what was changed and why instead of a mysterious rewrite.

## Inputs to ask for
1. The complete draft text to edit.
2. English variant preference (US or UK spelling).
3. How light or tight the edit should be (light proofread vs. tight line edit).

## Steps
1. Fix spelling, punctuation, subject-verb agreement, and inconsistent capitalization.
2. Cut filler phrases ('in order to', 'due to the fact that', 'very unique') and repeated points.
3. Convert clunky passive sentences to active voice where clarity improves.
4. Preserve the author's natural personality, vocabulary, and core arguments.
5. Compare word count before and after.
6. Provide a short edit log highlighting the most useful fixes.

## Output format
Return a Markdown edit with:
- `### Polished Version` (clean edited text)
- `### Word Count` (Before vs. After)
- `### Key Edits Made` (table: `Original Phrase | Edited Version | Reason` with 4 to 6 top edits)
Target length: 180 to 380 words.

## Quality checklist
- [ ] Author's original voice and meaning remain intact.
- [ ] All grammar and spelling errors are corrected consistently.
- [ ] Word count reduction comes from cutting fluff, not cutting facts.
- [ ] Edit log explains the top fixes clearly.

## Avoid
- Rewriting the piece into a generic corporate voice.
- Introducing spelling inconsistencies between US and UK English.
- Flagging stylistic choices as grammar errors when they work well.
