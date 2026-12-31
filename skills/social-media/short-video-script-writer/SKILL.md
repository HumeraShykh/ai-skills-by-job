---
name: short-video-script-writer
description: "Writes a tight 30-to-60-second vertical video script for Reels, TikTok, or YouTube Shorts with timed visual cues, spoken lines, and on-screen text. Use when filming quick tips, demos, or behind-the-scenes clips."
---

# Short Video Script Writer

## When to use
- You want to film a quick tip or product demo without rambling on camera.
- You need clear B-roll and on-screen caption cues alongside spoken dialogue.
- Your past short videos took 10 seconds to get to the point and lost viewers early.

## Inputs to ask for
1. Topic or tip for the video.
2. Target duration (30, 45, or 60 seconds).
3. Filming style (talking head, hands-on demo, voiceover over B-roll, or screen recording).
4. One simple closing action (save, follow, comment, or check link).

## Steps
1. Calculate spoken word budget (roughly 2.2 to 2.5 words per second: ~75 words for 30s, ~130 words for 60s).
2. Write a crisp 0-to-3-second visual + spoken hook that shows the problem or end result immediately.
3. Structure the middle into 2 to 3 fast, concrete beats with clear camera/B-roll directions.
4. Pair each beat with short on-screen text (max 6 words) for silent viewers.
5. Write a natural 3-to-5-second closing line with one clear action.
6. Read spoken lines aloud mentally to make sure they sound natural, not scripted.

## Output format
Return a Markdown script with:
- `### Script Details` (target length, word count, filming style)
- `### Timed Shot-by-Shot Script` table with columns: `Time | Visual / Action | Spoken Line | On-Screen Text`
- `### Caption & Filming Tip` (2 short bullets)
Target length: 180 to 340 words.

## Quality checklist
- [ ] Spoken word count realistically fits the target duration.
- [ ] First 3 seconds immediately state or show what the viewer gets.
- [ ] On-screen text is brief and readable on a phone.
- [ ] Tone sounds spoken and natural, not like an essay.

## Avoid
- Opening with 'Hey guys, welcome back to my channel, today I want to talk about...'.
- Cramming 250 spoken words into a 45-second script.
- Using complex studio shots when the user films solo on a phone.
