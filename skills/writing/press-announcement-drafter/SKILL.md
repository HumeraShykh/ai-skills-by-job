---
name: press-announcement-drafter
description: "Drafts a factual press announcement in standard release structure, with a clear headline, lead paragraph, supporting details, quotes supplied by the organisation and media contact details. Use when sharing a launch, partnership, event, appointment or milestone with journalists, local outlets or community listings."
license: MIT
metadata:
  version: "1.0.0"
---

# Press Announcement Drafter

## When to use
- An organisation wants to announce news to local media or community outlets.
- A draft announcement reads like an advertisement rather than news.
- Event details, quotes or contact information need to be organised into a release.

## Inputs to ask for
1. The news and why it matters now.
2. Key facts: who, what, when, where, and any figures supplied.
3. Approved quotes with names and titles.
4. Media contact details and any boilerplate description.

## Steps
1. Confirm the news angle: what is new and why it matters to the outlet's readers.
2. Write a headline that states the news in plain words, without slogans.
3. Write a lead paragraph covering who, what, when, where and why in two or three sentences.
4. Add supporting paragraphs with details, background and supplied figures only.
5. Include quotes exactly as approved; if none were supplied, add a marked slot for a quote.
6. Add practical details for events, such as date, time, location and how to attend.
7. End with media contact details and a short boilerplate if provided.
8. Flag any missing facts rather than filling them in.

## Output format
Return a Markdown release with:
- `### Headline`
- `### Dateline and Lead`
- `### Details` (2 to 3 short paragraphs)
- `### Quote`
- `### Event Details` (if applicable)
- `### Media Contact`
- `### Facts to Confirm` (bullets, or "None")
Target length: 250 to 450 words.

## Quality checklist
- [ ] The headline states the news plainly.
- [ ] The lead covers the key facts.
- [ ] Only supplied figures and quotes are used.
- [ ] Media contact details are included or marked missing.
- [ ] Missing facts are listed for confirmation.

## Avoid
- Writing promotional slogans instead of news.
- Inventing quotes or attributing words to people.
- Burying the news below background information.
- Adding superlatives that cannot be supported.
- Missing details (press announcement drafter): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
