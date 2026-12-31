---
name: social-bio-and-profile-writer
description: "Writes clear profile bios within platform character limits for Instagram, TikTok, X, LinkedIn or YouTube, stating who you are, who you help and what to do next. Use when launching or refreshing a social profile, or when a bio is vague, crowded or missing a clear next step."
license: MIT
metadata:
  version: "1.0.0"
---

# Social Bio and Profile Writer

## When to use
- A new profile needs a bio that explains who you are and what you offer.
- An existing bio is vague or filled with unrelated details.
- You need versions of a bio for platforms with different limits.

## Inputs to ask for
1. Who you are and what you do.
2. Audience and what they should do next.
3. Platforms and their character limits.
4. Tone and key facts, such as location or credentials.

## Steps
1. Identify the core message: who you are, who you help and what you offer.
2. Check the character limit for each platform.
3. Write the first line to state what you do clearly.
4. Add one distinguishing fact, such as location, specialty or experience, if supplied.
5. Add a next step, such as booking, visiting a link or following for certain content.
6. Use line breaks or simple separators for readability where the platform allows.
7. Avoid jargon, vague claims and too many emojis.
8. Provide character counts.

## Output format
Return a Markdown set with:
- `### Bio Options` table: `Platform | Bio | Characters`
- `### Profile Notes` (bullets on link, name field or highlights)
Target length: 150 to 380 words.

## Quality checklist
- [ ] Each bio fits the platform limit.
- [ ] The bio says who you are and what you offer.
- [ ] A next step is included.
- [ ] Character counts are shown.

## Avoid
- Using vague phrases that could fit any account.
- Stuffing keywords or hashtags.
- Claiming credentials not supplied.
- Overloading bios with emojis.
- Missing details (social bio and profile writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [LinkedIn Headline and About](../../cvs-and-jobs/linkedin-headline-and-about/SKILL.md) (for a LinkedIn headline and About section).
