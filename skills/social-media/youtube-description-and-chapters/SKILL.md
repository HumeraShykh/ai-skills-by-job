---
name: youtube-description-and-chapters
description: "Writes a clear, searchable YouTube video description, formatted timestamp chapters, resource links block, and a pinned comment prompt. Use when uploading a tutorial, review, or walkthrough video to YouTube."
---

# YouTube Description and Chapters

## When to use
- You finished editing a YouTube video and need a clean description before hitting Publish.
- You want properly formatted chapters starting at `0:00` so viewers can jump to the exact step they need.
- You want a friendly pinned comment to spark helpful viewer replies.

## Inputs to ask for
1. Video title and 2-to-4-sentence summary of what the video covers.
2. Rough list of key sections and their timestamps (or outline to place timestamps into).
3. Any links, tools, or free downloads mentioned in the video.
4. Optional related video or next step for viewers.

## Steps
1. Write a crisp 2-line opening summary (under 150 characters for the first sentence) that shows clearly above YouTube's 'Show more' fold.
2. Add a short 3-bullet 'What You Will Learn' section using natural search terms viewers actually type.
3. Format clickable YouTube Chapters starting strictly at `0:00` with concise, descriptive labels (at least 3 chapters, ascending order).
4. Organize mentioned tools or links cleanly under a `Resources Mentioned` heading.
5. Draft one short, conversational Pinned Comment that invites viewers to share a question or experience.
6. Keep the entire description clean without blocks of 30 spammy tags.

## Output format
Return a Markdown upload kit with:
- `### Video Description` (ready to paste: Opening Summary, Chapters, Resources, Next Watch)
- `### Pinned Comment` (2 to 3 lines)
- `### Optional Hashtags` (3 clean hashtags for the bottom of the description)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Chapters start strictly at `0:00` and stay in ascending time order.
- [ ] First two lines clearly summarize the video before the 'Show more' cutoff.
- [ ] No unmentioned links or fake timestamps are invented (mark missing times `[MM:SS]` if needed).
- [ ] Hashtags stay to 3 clean, relevant terms.

## Avoid
- Dumping a paragraph of 40 comma-separated keywords at the bottom (violates YouTube spam policies).
- Forgetting `0:00` on the first chapter (which breaks YouTube chapter detection).
- Using vague chapter names like 'Part 1' and 'Part 2'.
