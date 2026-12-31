---
name: interview-question-scripter
description: "Writes a neutral, open-ended interview script for user, customer or research interviews, with warm-up, core and closing questions, follow-up probes and notes on questions to avoid. Use when preparing discovery interviews for a product, service, community project or study and you want honest experiences rather than opinions shaped by the questions."
license: MIT
metadata:
  version: "1.0.0"
---

# Interview Question Scripter

## When to use
- You are planning interviews to understand people's experiences or needs.
- Earlier interviews produced polite but unhelpful answers.
- A team needs a shared script so interviews are consistent.

## Inputs to ask for
1. The research goal and decisions the interviews should inform.
2. Who will be interviewed and how long the interview lasts.
3. Topics that must be covered.
4. Any sensitive topics or consent requirements.

## Steps
1. Turn the research goal into three to five learning questions.
2. Start with an easy warm-up question about the participant's context.
3. Write core questions about past behaviour and specific experiences, such as asking about the last time something happened.
4. Avoid leading questions, yes or no questions, and questions about hypothetical future behaviour where past behaviour is more reliable.
5. Add follow-up probes such as asking for an example or what happened next.
6. Keep the number of questions realistic for the time, allowing about three to five minutes per core question.
7. Include consent wording and a closing question inviting anything else.
8. Flag sensitive topics and suggest neutral wording.

## Output format
Return a Markdown script with:
- `### Learning Questions` (3 to 5 bullets)
- `### Introduction and Consent` (short script)
- `### Interview Questions` (numbered, grouped into Warm-up, Core and Closing, with probes)
- `### Questions to Avoid` table: `Avoid | Why | Better Version`
Target length: 250 to 450 words.

## Quality checklist
- [ ] Questions focus on past experiences and behaviour.
- [ ] Questions are open and neutral.
- [ ] The number of questions fits the interview length.
- [ ] Consent and a closing question are included.

## Avoid
- Asking participants to predict what they would do.
- Asking leading questions that suggest an answer.
- Pitching the product during discovery interviews.
- Collecting sensitive personal details that are not needed.
- Missing details (interview question scripter): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
Related skills: [Customer Testimonial Interviewer](../../marketing/customer-testimonial-interviewer/SKILL.md) (for testimonial interviews and quote polishing).
