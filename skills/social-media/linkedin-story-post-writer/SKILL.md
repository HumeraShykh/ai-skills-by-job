---
name: linkedin-story-post-writer
description: "Drafts a grounded first-person LinkedIn post built around a real lesson, project experience, mistake or workflow, with a clear opening line, short paragraphs, a takeaway and an optional discussion prompt. Use when sharing work experience on LinkedIn to start thoughtful professional discussion without exaggerated storytelling."
license: MIT
metadata:
  version: "1.0.0"
---

# LinkedIn Story Post Writer

## When to use
- You want to share a real work lesson or project experience on LinkedIn.
- A draft post sounds like a sales pitch or exaggerated story.
- You have notes or a rough idea but struggle to structure the post.

## Inputs to ask for
1. The experience, lesson or idea, with real details.
2. The audience and what they should take away.
3. Tone preferences.
4. Whether to include a question or call to action.

## Steps
1. Identify the core lesson in one sentence.
2. Write an opening line that states the situation or lesson clearly, without clickbait.
3. Tell the story in order: context, what happened, what you learned.
4. Use only real details; do not invent numbers, dialogue or outcomes.
5. Keep paragraphs short, one to three lines.
6. Give readers two or three concrete takeaways drawn from the supplied lesson, then, if useful, a genuine question.
7. Avoid engagement bait, such as asking readers to comment a single word.
8. Check length: usually 120 to 250 words.

## Output format
Return a Markdown post with:
- `### Post Draft`
- `### Alternative Opening Lines` (2 bullets)
- `### Notes` (bullets on tone or details to confirm)
Target length: 180 to 400 words.

## Quality checklist
- [ ] The post is based on real details.
- [ ] The opening line is clear and honest.
- [ ] The takeaways are concrete and useful to the reader.
- [ ] Paragraphs are short.

## Avoid
- Inventing stories, results or quotes.
- Using one-line paragraphs for every sentence.
- Ending with engagement bait.
- Turning a lesson into a sales pitch.
- Missing details (linkedin story post writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Thread Structurer](../thread-structurer/SKILL.md) (for a multi-post thread); [Carousel Slide Outliner](../carousel-slide-outliner/SKILL.md) (for a slide carousel).
