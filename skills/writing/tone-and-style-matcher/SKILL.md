---
name: tone-and-style-matcher
description: "Rewrites a draft to match a target brand voice or personal writing style shown in sample text, analysing sentence length, vocabulary, warmth and formatting while keeping every original fact. Use when adapting copy written by someone else so it sounds consistent with your brand, publication or personal voice."
license: MIT
metadata:
  version: "1.0.0"
---

# Tone and Style Matcher

## When to use
- Copy written by a contractor or colleague does not sound like your brand.
- You have sample writing you like and want a new draft to match it.
- Several pieces need a consistent voice before publishing.

## Inputs to ask for
1. One to three samples of the target style.
2. The draft to rewrite.
3. Any written voice guidelines or words to avoid.
4. The audience and channel.

## Steps
1. Analyse the samples for sentence length, vocabulary level, formality, warmth, humour, punctuation and formatting habits.
2. Summarise the voice in three or four specific traits with short evidence from the samples.
3. Identify where the draft differs from those traits.
4. Rewrite the draft to match the traits while keeping all facts, offers and calls to action.
5. Keep required terms, names and legal wording unchanged.
6. If the samples conflict with each other, point it out and follow the most recent or the guidelines.
7. List the main adjustments so the user can apply the style again.

## Output format
Return a Markdown response with:
- `### Voice Traits` (3 to 4 bullets with evidence)
- `### Rewritten Draft`
- `### Style Adjustments` (3 to 5 bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Voice traits are based on the supplied samples.
- [ ] The rewrite keeps every fact and offer from the draft.
- [ ] Differences between samples are noted.
- [ ] Adjustments are specific enough to reuse.

## Avoid
- Copying sentences directly from the samples.
- Adding claims or offers to make the draft sound livelier.
- Imitating a living writer's distinctive style for deceptive purposes.
- Changing required legal or product wording.
- Missing details (tone and style matcher): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Proofread and Tighten](../proofread-and-tighten/SKILL.md) (for a final grammar and clarity edit).
