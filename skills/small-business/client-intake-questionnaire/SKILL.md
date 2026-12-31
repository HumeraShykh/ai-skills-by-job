---
name: client-intake-questionnaire
description: "Creates a focused, client-friendly onboarding questionnaire that gathers goals, scope details, assets, preferences, contacts and approvals before project work begins, with question types and notes on what to ask later. Use when welcoming a newly signed client so kickoff conversations are productive and fewer details are missed."
license: MIT
metadata:
  version: "1.0.0"
---

# Client Intake Questionnaire

## When to use
- A new client has signed and you need key details before kickoff.
- Kickoff calls spend too long collecting basic information.
- Projects stall because assets, access or approvals were not collected early.

## Inputs to ask for
1. Your service and typical project type.
2. Information you need before starting work.
3. Assets, access or approvals required.
4. Preferred format, such as form or document.

## Steps
1. List what you must know to start work, and separate what can wait until kickoff.
2. Group questions into sections: about the client, goals, project details, assets and access, preferences, contacts and approvals.
3. Write clear questions with examples where helpful.
4. Choose answer types: short text, long text, multiple choice or file upload.
5. Mark required questions and keep the total manageable.
6. Avoid asking for sensitive information that is not needed.
7. Add a short introduction explaining why the questions are asked and how long it takes.
8. Note which answers to review before kickoff.

## Output format
Return a Markdown questionnaire with:
- `### Introduction` (2 sentences)
- `### Questions` table: `Section | Question | Answer Type | Required`
- `### Review Before Kickoff` (bullets)
Target length: 220 to 450 words.

## Quality checklist
- [ ] Questions cover what is needed to start work.
- [ ] Questions are grouped and clearly worded.
- [ ] Required questions are marked.
- [ ] No unnecessary sensitive information is requested.

## Avoid
- Asking too many questions before kickoff.
- Using jargon clients may not understand.
- Requesting passwords through a questionnaire.
- Leaving asset and access needs until later.
- Missing details (client intake questionnaire): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
