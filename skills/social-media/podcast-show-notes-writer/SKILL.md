---
name: podcast-show-notes-writer
description: "Turns a podcast transcript, outline or recording notes into clear episode show notes with a summary, key takeaways, chapter timestamps, guest details, resources and links. Use when publishing an episode to podcast platforms or a website and you want notes that help listeners find and revisit key moments."
license: MIT
metadata:
  version: "1.0.0"
---

# Podcast Show Notes Writer

## When to use
- A new episode needs show notes before publishing.
- Existing notes are a short paragraph that does not help listeners navigate.
- Guests or resources mentioned in the episode need to be listed.

## Inputs to ask for
1. Transcript, outline or notes, with timestamps if available.
2. Episode title, number and guest details.
3. Resources, links or books mentioned.
4. Platform and length preferences.

## Steps
1. Identify the episode topic and main discussion points.
2. Write a short summary of two to four sentences.
3. List three to six key takeaways based on what was actually said.
4. Create chapters with timestamps from the transcript or notes; if timestamps are missing, list chapters without times and flag them.
5. Add guest bio and links if provided.
6. List mentioned resources with links if supplied.
7. Add a short call to action, such as subscribing or visiting a page.
8. Flag missing details.

## Output format
Return a Markdown set of notes with:
- `### Episode Summary`
- `### Key Takeaways` (bullets)
- `### Chapters` (timestamps and titles)
- `### Guest and Resources`
- `### Details to Confirm` (missing timestamps, links or guest details)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Summary and takeaways reflect the episode.
- [ ] Timestamps are used only when provided.
- [ ] Resources are listed accurately.
- [ ] Missing details are flagged.

## Avoid
- Inventing timestamps or quotes.
- Writing notes that misrepresent the guest's views.
- Adding links that were not provided without marking them.
- Making notes too long to scan.
- Missing details (podcast show notes writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [YouTube Description and Chapters](../youtube-description-and-chapters/SKILL.md) (for a YouTube video description).
