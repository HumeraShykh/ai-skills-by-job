---
name: resume-bullet-improver
description: "Rewrites vague job duties on a resume or CV into clear, action-and-outcome bullet points grounded strictly in the user's real experience without inventing fake metrics. Use when updating your resume for a new role or internship."
---

# Resume Bullet Improver

## When to use
- Your resume bullets read like a job description ('Responsible for managing emails and spreadsheets').
- You want stronger, tighter phrasing that fits cleanly on one or two lines per bullet.
- You want to highlight real impact without exaggerating or fabricating numbers.

## Inputs to ask for
1. The 3 to 6 current resume bullets (or rough notes on what you actually did in that role).
2. Your job title and the target role you are applying for.
3. Any real numbers, tools, team sizes, or observable results you remember (optional).

## Steps
1. Review each original bullet to spot weak openings ('Responsible for', 'Helped with', 'Duties included').
2. Rewrite every bullet using a clean Action Verb + Specific Scope/Method + Real Outcome structure.
3. Keep strictly to facts the user supplied—if a metric would strengthen a bullet, add a short bracketed suggestion like `[optional: add approximate weekly count]` instead of inventing numbers.
4. Keep each bullet concise (14 to 24 words) so recruiters can scan a page quickly.
5. Align vocabulary naturally with the target role without stuffing awkward buzzwords.
6. List 2 quick follow-up questions that could uncover real numbers the user forgot to mention.

## Output format
Return a Markdown edit with:
- `### Before & After Bullets` table with columns: `Original | Improved Bullet | What Got Stronger`
- `### Optional Details to Add If True` (2 short prompts)
Target length: 180 to 320 words.

## Quality checklist
- [ ] Every bullet opens with a specific, active past-tense verb (or present tense for a current role).
- [ ] Zero fake percentages, dollar figures, or inflated titles are invented.
- [ ] Each bullet stays tight and scannable (under 25 words).
- [ ] Word choice connects naturally to the user's target job.

## Avoid
- Fabricating numbers like 'increased efficiency by 47%' out of thin air.
- Using hollow buzzwords like 'synergized', 'spearheaded paradigm shifts', or 'rockstar'.
- Writing 4-line paragraph bullets.
