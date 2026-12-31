---
name: resume-bullet-improver
description: "Rewrites vague CV or resume bullets into clear action-and-result statements grounded strictly in the person's real experience, suggesting where real numbers could be added instead of inventing them. Use when updating a CV for a new role, internship or career change."
license: MIT
metadata:
  version: "1.0.0"
---

# Resume Bullet Improver

## When to use
- CV bullets read like job duties, starting with phrases such as responsible for.
- You want bullets that show what you did and the outcome.
- You want stronger wording without exaggerating.

## Inputs to ask for
1. Current bullets or notes on what you did.
2. Current and target role.
3. Real numbers, tools or results, if known.

## Steps
1. Identify weak openings and vague wording.
2. Rewrite each bullet with an action verb, specific task and outcome if known.
3. Use only supplied facts; suggest where real numbers could be added. Do not add context or filler words the user did not supply.
4. Keep bullets concise.
5. Align wording with the target role naturally.
6. List questions to uncover real details.

## Output format
Return a Markdown edit with:
- `### Before and After Bullets` table: `Original | Improved Bullet | What Changed`
- `### Details to Add If True` (bullets)
Target length: 180 to 380 words.

## Quality checklist
- [ ] Bullets start with action verbs.
- [ ] No numbers or results are invented.
- [ ] Bullets are concise.
- [ ] Wording fits the target role.

## Avoid
- Inventing metrics.
- Using buzzwords, or adding context or filler words the user did not supply.
- Writing long paragraph bullets.
- Changing job titles.
- Missing details (resume bullet improver): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Tailored Cover Letter Writer](../tailored-cover-letter-writer/SKILL.md) (for the cover letter); [LinkedIn Headline and About](../linkedin-headline-and-about/SKILL.md) (for the LinkedIn profile).
