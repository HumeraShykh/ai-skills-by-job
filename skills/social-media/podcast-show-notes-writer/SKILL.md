---
name: podcast-show-notes-writer
description: "Turns a podcast episode transcript, outline, or recording notes into clear episode summaries, key takeaways, chapter timestamps, and guest links. Use when publishing a podcast episode to Apple Podcasts, Spotify, and your website."
---

# Podcast Show Notes Writer

## When to use
- You finished recording an episode and need polished show notes for your podcast host and blog.
- Your past episode descriptions were two rushed sentences that gave listeners no reason to press play.
- You want clean guest links and topic timestamps ready to paste.

## Inputs to ask for
1. Episode number, title (or working topic), and guest name/role (if interview).
2. Episode outline, rough notes, or transcript excerpt.
3. Key timestamps (if available) and any books, tools, or guest links mentioned.

## Steps
1. Write a crisp 2-to-3-sentence episode summary naming who the episode helps and the core question explored.
2. Extract 4 to 5 concrete 'What We Cover' bullets highlighting specific stories, frameworks, or practical tips.
3. Format clean chapter timestamps if supplied (or clean topic markers if timestamps were not provided).
4. Organize guest bio (2 lines) and mentioned links neatly.
5. Draft 2 concise episode title options that clearly state the topic without clickbait.
6. Verify every detail, guest name, and tool mention matches the source notes.

## Output format
Return a Markdown show-notes page with:
- `### Episode Title Options` (2 bullets)
- `### Episode Summary` (2 to 3 sentences)
- `### Key Takeaways` (4 to 5 bullets)
- `### Timestamps` (formatted list)
- `### Guest & Mentioned Links` (clean bullet list)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Summary clearly explains why a listener should press play.
- [ ] Takeaways are specific rather than vague ('We talked about marketing').
- [ ] All guest names, roles, and mentioned tools match the input accurately.
- [ ] Formatting pastes cleanly into Apple Podcasts and Spotify descriptions.

## Avoid
- Inventing timestamps or guest URLs not supplied by the user.
- Writing a 900-word essay when listeners skim show notes on their phone.
- Spoiling every punchline instead of highlighting the practical themes.
