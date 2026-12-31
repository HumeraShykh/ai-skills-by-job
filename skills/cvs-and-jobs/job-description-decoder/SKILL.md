---
name: job-description-decoder
description: "Breaks down a pasted job posting into true must-have skills, nice-to-haves, hidden role priorities, resume keywords to emphasize honestly, and smart questions to ask in interviews. Use when tailoring your application or deciding whether to apply."
---

# Job Description Decoder

## When to use
- A job posting lists 18 bullet points and you cannot tell which 4 actually matter most.
- You are unsure whether you meet enough requirements to apply confidently.
- You want smart, specific questions to ask the recruiter or hiring manager.

## Inputs to ask for
1. The pasted job description text.
2. Optional brief summary of your own background so gaps and matches can be mapped clearly.

## Steps
1. Separate the posting into Core Must-Haves (non-negotiable day-one skills), Nice-to-Haves (trainable or wishlist items), and Likely Day-to-Day Reality.
2. Identify 5 to 8 plain keywords and tools from the posting that an applicant should highlight on their resume IF they genuinely have that experience.
3. Spot any vague phrases or potential red flags to clarify politely (such as 'wear many hats', unclear reporting lines, or wide scope for one role).
4. Draft 3 thoughtful questions the candidate can ask during screening or interviews to evaluate real fit.
5. If the user shared their background, give a calm, realistic Fit Snapshot noting strengths and honest gaps.

## Output format
Return a Markdown breakdown with:
- `### Role in Plain English` (2 sentences)
- `### Must-Haves vs. Nice-to-Haves` (2-column table)
- `### Keywords to Highlight (If Genuine)` (bulleted list)
- `### Things to Clarify / Questions to Ask` (3 numbered interview questions)
Target length: 220 to 360 words.

## Quality checklist
- [ ] Every requirement analyzed comes directly from the pasted posting.
- [ ] Resume keyword advice explicitly stresses honesty (never claim skills you lack).
- [ ] Interview questions sound thoughtful, curious, and professional.
- [ ] Potential ambiguities in the posting are flagged neutrally.

## Avoid
- Advising applicants to lie or paste invisible keyword blocks on their resume.
- Being overly cynical about normal job-description phrasing.
- Repeating the entire job posting word for word.
