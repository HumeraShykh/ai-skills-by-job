---
name: job-description-decoder
description: "Breaks down a pasted job posting into likely must-have requirements, nice-to-haves, role priorities, keywords to reflect honestly in an application and questions to ask in interviews. Use when deciding whether to apply or tailoring a CV and cover letter to a specific role."
license: MIT
metadata:
  version: "1.0.0"
---

# Job Description Decoder

## When to use
- You are deciding whether a job is worth applying for.
- You want to tailor your CV to a job posting.
- A posting is long or unclear about what matters most.

## Inputs to ask for
1. The job posting text.
2. Your background summary, if tailoring.
3. Any concerns about fit.

## Steps
1. Identify the role's main purpose.
2. Separate requirements into likely must-haves and nice-to-haves based on wording such as required or preferred.
3. Identify priorities from repeated themes or responsibilities.
4. List keywords to reflect honestly if they match your experience.
5. Compare with your background if provided, noting matches and gaps.
6. Suggest interview questions.

## Output format
Return a Markdown breakdown with:
- `### Role Summary` (2 sentences)
- `### Requirements` table: `Requirement | Must-Have or Nice-to-Have | Your Match`
- `### Role Priorities` (bullets)
- `### Keywords to Reflect Honestly` (bullets)
- `### Interview Questions to Ask` (bullets)
Target length: 220 to 450 words.

## Quality checklist
- [ ] Must-haves and nice-to-haves are separated by wording.
- [ ] Matches are based on supplied background.
- [ ] Keywords are suggested only when honest.
- [ ] Interview questions are relevant.

## Avoid
- Encouraging applicants to claim skills they do not have.
- Treating every requirement as essential.
- Ignoring gaps.
- Guessing company details not in the posting.
- Missing details (job description decoder): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
