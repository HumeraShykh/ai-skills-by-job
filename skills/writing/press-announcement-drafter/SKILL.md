---
name: press-announcement-drafter
description: "Drafts a factual, journalist-ready company or product announcement formatted in standard press-release structure without marketing fluff. Use when sharing a new launch, partnership, local event, or milestone with media or community outlets."
---

# Press Announcement Drafter

## When to use
- You are launching a new product, store location, or community program and want local press coverage.
- You need a clean announcement for a partner newsletter or company newsroom.
- Your draft reads like a sales brochure and needs neutral journalistic structure.

## Inputs to ask for
1. Who is making the announcement, what is new, when it happens, and where.
2. Why it matters to customers or the local community (1 to 2 concrete facts).
3. One factual quote from a founder, director, or partner (with name and title).
4. Media contact name, email, and website link.

## Steps
1. Write a factual, specific headline under 15 words with no hype adjectives.
2. Open with a dateline (CITY, Date) and a lead paragraph answering Who, What, When, Where, and Why in 2 to 3 sentences.
3. Add 2 short body paragraphs giving concrete details, availability, or pricing facts.
4. Insert the attributed quote cleanly in the middle to add human perspective.
5. Close with a 2-sentence 'About [Organization]' boilerplate and media contact block.
6. Strip out superlatives like 'world-class', 'leading', or 'groundbreaking'.

## Output format
Return a Markdown press announcement with:
- `**FOR IMMEDIATE RELEASE**` header and Headline
- Dateline + Lead Paragraph
- 2 Body Paragraphs + Attributed Quote
- `### About [Organization]` and `### Media Contact`
Target length: 220 to 380 words.

## Quality checklist
- [ ] Lead paragraph answers Who, What, When, Where, and Why.
- [ ] Tone is neutral, third-person, and factual.
- [ ] No unverified superlatives or hype phrases appear.
- [ ] Contact details and availability facts match user input.

## Avoid
- Writing in first-person ('We are so excited to announce!').
- Burying the actual news in paragraph four.
- Inventing quotes, statistics, or partner endorsements.
