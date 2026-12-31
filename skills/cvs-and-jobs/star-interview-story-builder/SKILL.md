---
name: star-interview-story-builder
description: "Structures real work, volunteer or academic experiences into concise Situation, Task, Action and Result interview stories of about 60 to 90 seconds, with follow-up prompts and notes on details to confirm. Use when preparing for behavioural interview questions such as describing a time you solved a problem or handled conflict."
license: MIT
metadata:
  version: "1.0.0"
---

# STAR Interview Story Builder

## When to use
- You are preparing for behavioural interview questions.
- Your interview answers are too long or unfocused.
- You have experiences but struggle to explain your role and result.

## Inputs to ask for
1. The experience or story.
2. The interview question or competency.
3. Your specific actions and the outcome.
4. Target role.

## Steps
1. Identify the competency the question tests.
2. Choose a relevant real experience.
3. Structure the story: Situation, Task, Action, Result.
4. Focus most of the answer on actions you took.
5. Use only real outcomes; describe qualitative results if no numbers exist.
6. Keep the answer to about 60 to 90 seconds.
7. Add a short reflection or lesson if useful.
8. List follow-up questions an interviewer might ask.

## Output format
Return a Markdown story with:
- `### STAR Story` (Situation, Task, Action, Result)
- `### Short Version`
- `### Possible Follow-Up Questions` (bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] The story uses a real experience.
- [ ] Actions focus on the candidate's role.
- [ ] Results are not invented.
- [ ] Length suits a spoken answer.

## Avoid
- Inventing results or details.
- Spending too long on background.
- Using we without explaining your own actions.
- Memorising a script word for word.
- Missing details (star interview story builder): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
