---
name: short-video-script-writer
description: "Writes a timed 15 to 60 second vertical video script for Reels, TikTok or Shorts, with a clear opening hook, spoken lines, on-screen text, shot notes and a closing action. Use when filming quick tips, demonstrations, product walkthroughs or behind-the-scenes clips."
license: MIT
metadata:
  version: "1.0.0"
---

# Short Video Script Writer

## When to use
- You want to turn one tip or idea into a short vertical video.
- A video draft takes too long to get to the point.
- You need a shot list before filming.

## Inputs to ask for
1. The topic or tip and the audience.
2. Platform and target length.
3. Visuals available, such as product, location or screen recording.
4. Desired action at the end.

## Steps
1. Choose one point for the video.
2. Write an opening hook in the first two or three seconds that states the point or problem.
3. Plan spoken lines that are short and conversational.
4. Add on-screen text that supports the spoken lines.
5. Add shot notes for each segment.
6. Time the script to the target length, about 2.5 words per second for speech.
7. End with one clear action, such as saving or trying the tip.
8. Suggest captions for accessibility.

## Output format
Return a Markdown script with:
- `### Video Goal` (1 sentence)
- `### Script` table: `Time | Shot | Spoken Line | On-Screen Text`
- `### Caption`
Target length: 180 to 400 words.

## Quality checklist
- [ ] The hook appears in the first seconds.
- [ ] The script covers one point.
- [ ] Timing fits the target length.
- [ ] Captions are suggested.

## Avoid
- Starting with a long introduction.
- Cramming several tips into one short video.
- Using misleading hooks.
- Relying on sound alone without on-screen text.
- Missing details (short video script writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
