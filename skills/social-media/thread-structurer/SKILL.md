---
name: thread-structurer
description: "Turns a complex idea, mini-guide or breakdown into a readable thread of 5 to 10 posts for X, Threads or Bluesky, with a clear first post, logical pacing, per-post character limits and a closing post. Use when a topic needs more room than one post but should stay easy to follow."
license: MIT
metadata:
  version: "1.0.0"
---

# Thread Structurer

## When to use
- An idea is too long for one post but suits a short series.
- A draft thread repeats points or loses readers midway.
- You want to adapt a blog post or newsletter into a thread.

## Inputs to ask for
1. The topic and source material.
2. Platform and its character limit.
3. Audience.
4. Goal, such as explaining, teaching or starting discussion.

## Steps
1. Identify the main point of the thread.
2. Write the first post to state the topic and why it matters, so readers want to continue.
3. Break the content into one point per post, in logical order.
4. Keep each post within the platform's character limit.
5. Use numbering if it helps readers follow the sequence.
6. Add examples where they clarify a point.
7. Write a closing post that summarises and, if suitable, invites replies.
8. Check that each post makes sense if read on its own.

## Output format
Return a Markdown thread with:
- `### Thread Goal` (1 sentence)
- `### Posts` (numbered posts, each with character count)
Target length: 200 to 450 words.

## Quality checklist
- [ ] The first post states the topic clearly.
- [ ] Each post covers one point.
- [ ] Posts stay within the character limit.
- [ ] The closing post summarises the thread.

## Avoid
- Using clickbait in the first post.
- Splitting one sentence across posts.
- Exceeding character limits.
- Ending without a summary.
- Missing details (thread structurer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [LinkedIn Story Post Writer](../linkedin-story-post-writer/SKILL.md) (for a single LinkedIn post).
