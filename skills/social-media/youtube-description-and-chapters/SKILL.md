---
name: youtube-description-and-chapters
description: "Writes a clear YouTube video description with a short summary, timestamp chapters, resource links, credits and a pinned comment, based on the video content. Use when uploading a tutorial, review, interview or walkthrough and you want viewers to understand and navigate the video."
license: MIT
metadata:
  version: "1.0.0"
---

# YouTube Description and Chapters

## When to use
- A video is ready to upload and needs a description.
- A long video would benefit from chapters.
- Existing descriptions are missing links, credits or a clear summary.

## Inputs to ask for
1. Video title, topic and transcript or outline.
2. Timestamps for sections, if available.
3. Links, resources and credits to include.
4. Channel details and preferred call to action.

## Steps
1. Write the first two lines as a clear summary, since they show before the description expands.
2. Add a short paragraph with more detail about what viewers will learn or see.
3. Create chapters starting at 00:00, with at least three chapters, each at least 10 seconds long.
4. List resources and links mentioned in the video.
5. Add credits for music, footage or contributors.
6. Add a short call to action suited to the channel.
7. Write a pinned comment that invites a relevant response.
8. Flag missing timestamps or links.

## Output format
Return a Markdown upload kit with:
- `### Video Description`
- `### Chapters`
- `### Pinned Comment`
- `### Details to Confirm` (bullets, or "None")
Target length: 200 to 420 words.

## Quality checklist
- [ ] The first lines summarise the video.
- [ ] Chapters start at 00:00 and follow the rules.
- [ ] Links and credits are included or flagged.
- [ ] The pinned comment is relevant.

## Avoid
- Stuffing keywords or tags into the description.
- Inventing timestamps.
- Using misleading descriptions.
- Adding unrelated links.
- Missing details (youtube description and chapters): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Podcast Show Notes Writer](../podcast-show-notes-writer/SKILL.md) (for podcast episode show notes).
