---
name: thread-structurer
description: "Turns a complex idea, mini-guide, or breakdown into a readable 6-to-10-post thread for X, Threads, or Bluesky with clear pacing and strict per-post character limits. Use when a topic needs more room than one post without losing reader momentum."
---

# Thread Structurer

## When to use
- You have a useful 5-step breakdown or story that is too long for a single post.
- Your threads lose readers halfway because posts ramble or split mid-thought.
- You want every individual post in the thread to fit cleanly under 280 characters.

## Inputs to ask for
1. Platform (X 280 chars, Bluesky 300 chars, or Threads 500 chars).
2. Core topic, workflow, or story notes.
3. Target audience and desired length (6 to 10 posts).
4. Optional closing note or link for the final post.

## Steps
1. Craft Post 1 as a standalone promise explaining what the reader will learn—never force people to click just to understand the topic.
2. Give each middle post exactly one complete thought or step so no sentence cuts awkwardly across two posts.
3. Keep every post strictly under the platform's character limit with room to breathe (aim for 180 to 250 chars on X).
4. Vary rhythm slightly (short step, concrete example, quick contrast) so the thread feels lively.
5. Use the second-to-last post for a crisp recap and the final post for a natural closing question or resource link.
6. Verify character limits on every post.

## Output format
Return a Markdown thread with:
- `### Thread Draft` (numbered `1/N` through `N/N`, each with exact text and character count)
- `### Visual Suggestion` (1 simple graphic or screenshot idea for Post 1)
Target length: 240 to 420 words.

## Quality checklist
- [ ] Every single post fits under the platform's character limit.
- [ ] Each post completes one clear idea without dangling mid-sentence.
- [ ] Post 1 is informative and free of engagement-bait cliches ('A thread 🧵👇' alone).
- [ ] Final post wraps up cleanly with one low-friction next step.

## Avoid
- Padding a 4-post idea into 15 weak posts.
- Starting with '99% of people get this wrong. Here is the secret...'.
- Exceeding 280 characters on X posts.
