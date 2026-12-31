---
name: linkedin-headline-and-about
description: "Writes a clear LinkedIn headline within the 220-character limit and a natural first-person About section aligned with a target role or freelance specialty, using only real experience. Use when refreshing a LinkedIn profile for a job search, promotion, career change or finding clients."
license: MIT
metadata:
  version: "1.0.0"
---

# LinkedIn Headline and About

## When to use
- Your LinkedIn headline is just a job title or unclear.
- Your About section is empty, outdated or too formal.
- You are targeting a new role or clients and want your profile to reflect it.

## Inputs to ask for
1. Current role and experience.
2. Target role or clients.
3. Key skills and achievements, with real details.
4. Tone preferences.

## Steps
1. Identify the target audience and what they should understand quickly.
2. Write three headline options within 220 characters, including role, specialty and value.
3. Write an About section in first person, starting with what you do.
4. Include relevant experience and skills with real examples.
5. End with what you are looking for or how to connect.
6. Avoid buzzwords and unsupported claims.
7. Provide character counts for headlines.

## Output format
Return a Markdown profile set with:
- `### Headline Options` table: `Headline | Characters`
- `### About Section`
- `### Notes` (bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Headlines are within 220 characters.
- [ ] About section is in first person.
- [ ] Content uses real experience.
- [ ] Tone is natural.

## Avoid
- Using buzzwords such as guru or ninja.
- Inventing achievements.
- Writing in third person unless requested.
- Keyword stuffing.
- Missing details (linkedin headline and about): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Social Bio and Profile Writer](../../social-media/social-bio-and-profile-writer/SKILL.md) (for short bios on other platforms).
