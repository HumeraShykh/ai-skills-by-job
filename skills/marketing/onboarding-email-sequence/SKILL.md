---
name: onboarding-email-sequence
description: "Writes a helpful welcome email sequence that guides new sign-ups or customers through their first days, with timing, goals, subject lines and one action per email. Use when new users join a newsletter, course, app or service and need clear next steps to get started."
license: MIT
metadata:
  version: "1.0.0"
---

# Onboarding Email Sequence

## When to use
- New subscribers or customers sign up but do not take the next step.
- A welcome sequence is missing or is a single generic email.
- New customers ask the same getting-started questions.

## Inputs to ask for
1. What people signed up for and what success looks like in the first week.
2. The first actions new users should take.
3. Common questions or problems early on.
4. Tone, sender name and any links or resources available.

## Steps
1. Define the first success moment, such as completing a profile, attending a first class or reading the starter guide.
2. Plan three to five emails across the first week or two, each with one goal.
3. Send the first email immediately: confirm what they signed up for and give one clear first step.
4. Use later emails to help with setup, answer common questions, share a useful resource and invite a reply.
5. Give each email one main action, with a link label that says what it does.
6. Space emails so readers are not overwhelmed, adjusting timing to how quickly people usually get started.
7. Keep claims factual and avoid pressure tactics.
8. Add a note on what to measure, such as clicks on the first-step link, without inventing benchmarks.

## Output format
Return a Markdown sequence with:
- `### Sequence Goal` (1 to 2 sentences)
- `### Sequence Overview` table: `Email | Timing | Goal | Subject Line`
- `### Email Drafts` (each with subject line, body and action link label)
Target length: 300 to 550 words.

## Quality checklist
- [ ] Each email has one goal and one main action.
- [ ] The first email confirms the sign-up and gives a first step.
- [ ] Common early questions are answered.
- [ ] Timing is spaced sensibly.
- [ ] No invented results or pressure tactics.

## Avoid
- Sending several emails in one day without a reason.
- Including multiple competing actions in one email.
- Using guilt or false urgency to push action.
- Ignoring common questions new users ask.
- Missing details (onboarding email sequence): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
