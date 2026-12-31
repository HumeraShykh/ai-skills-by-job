---
name: tone-and-style-matcher
description: "Rewrites a rough draft to match a target brand voice or personal writing style demonstrated by sample text. Use when adapting copy written by someone else so it sounds consistent with your brand or voice."
---

# Tone and Style Matcher

## When to use
- A team member drafted a webpage or email that is factually right but sounds stiff or off-brand.
- You are ghostwriting for a founder or client and want to match their natural rhythm.
- You need to adapt one message for two different channels (for example, formal report vs. warm email).

## Inputs to ask for
1. 1 to 3 short samples of the target voice (100 to 300 words total).
2. The rough draft that needs rewriting.
3. Any must-keep facts, names, or phrases.

## Steps
1. Analyze the sample text across 4 traits: sentence length, vocabulary level, warmth/formality, and punctuation habits.
2. Summarize the target style in 3 brief bullets before rewriting.
3. Rewrite the draft to mirror those exact traits while keeping every original fact intact.
4. Read the rewrite aloud mentally to check rhythm and natural flow.
5. List 3 specific adjustments made so the user can reuse the style rules later.

## Output format
Return a Markdown response with:
- `### Voice Profile Detected` (3 bullets)
- `### Rewritten Draft` (ready-to-use copy)
- `### Key Style Adjustments` (3 bullets)
Target length: 180 to 360 words.

## Quality checklist
- [ ] Every fact from the original draft is preserved.
- [ ] Rewrite reflects the sample's sentence rhythm and word choice.
- [ ] Style does not turn into caricature or exaggerated parody.
- [ ] Voice profile gives reusable traits the user can reference again.

## Avoid
- Copying sentences verbatim from the sample into the rewrite.
- Overdoing quirks (like adding too many exclamation marks or slang).
- Dropping factual details from the draft while chasing style.
