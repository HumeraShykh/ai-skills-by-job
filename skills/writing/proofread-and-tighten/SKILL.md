---
name: proofread-and-tighten
description: "Edits a finished draft for grammar, spelling, punctuation, repetition, weak phrasing and wordiness while keeping the author's voice and meaning, and lists the changes made. Use when doing a final polish before sending an important email, essay, article or web page."
license: MIT
metadata:
  version: "1.0.0"
---

# Proofread and Tighten

## When to use
- A draft is complete and needs a final check before sending or publishing.
- A text feels wordy or repetitive but should keep the author's style.
- You want to see what changed and why before accepting edits.

## Inputs to ask for
1. The draft to edit.
2. The audience and purpose.
3. Style preferences, such as UK or US spelling, or a style guide.
4. Level of edit: light proofread or tighter edit.

## Steps
1. Confirm the edit level. A light proofread fixes errors only; a tighter edit also cuts repetition and wordiness.
2. Fix spelling, grammar and punctuation, following the requested spelling variety.
3. Check consistency: names, capitalisation, numbers, dates and hyphenation.
4. Cut filler words and repeated ideas without removing meaning or the author's tone.
5. Replace weak phrasing with clearer wording only where it improves understanding.
6. Keep intentional stylistic choices, such as sentence fragments in informal writing, unless they cause confusion.
7. Flag facts, names or figures that look inconsistent but cannot be verified.
8. List the main edits so the author can review them.

## Output format
Return a Markdown edit with:
- `### Edited Draft`
- `### Main Edits` table: `Original | Edited | Reason`
- `### Checks for the Author` (bullets, or "None")
Target length: 200 to 450 words.

## Quality checklist
- [ ] Errors in spelling, grammar and punctuation are corrected.
- [ ] The author's voice and meaning are preserved.
- [ ] The edit level matches the request.
- [ ] Main edits are listed with reasons.
- [ ] Unverifiable inconsistencies are flagged.

## Avoid
- Rewriting the draft in a different voice.
- Cutting content that carries meaning.
- Changing facts or figures without flagging them.
- Mixing UK and US spelling.
- Missing details (proofread and tighten): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Plain English Rewriter](../plain-english-rewriter/SKILL.md) (to simplify jargon for a general audience); [Tone and Style Matcher](../tone-and-style-matcher/SKILL.md) (to match a target voice).
