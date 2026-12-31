---
name: interview-question-scripter
description: "Writes neutral, open-ended user or customer interview scripts without leading questions so participants share honest experiences. Use when preparing discovery interviews for a product, service, or academic research project."
---

# Interview Question Scripter

## When to use
- You are about to interview customers or users and want honest stories instead of polite yeses.
- Your draft questions accidentally nudge people ('Wouldn't you love a feature that...?').
- You need a timed 20-to-30-minute guide with warm-up, core questions, and wrap-up.

## Inputs to ask for
1. What you want to learn from the interviews (research goal).
2. Who you are interviewing (role, experience level, or customer type).
3. Interview length (for example, 20 or 30 minutes).
4. Any draft questions you already wrote (optional).

## Steps
1. Translate the research goal into 3 core learning objectives.
2. Write a calm 2-line opening script that explains how notes will be used and assures participants there are no wrong answers.
3. Draft 6 to 8 open-ended questions focused on recent past behavior ('Walk me through the last time...') rather than hypothetical futures ('Would you buy...?').
4. Add 1 or 2 short neutral follow-up probes under each core question ('What happened next?', 'How did you work around that?').
5. Include a closing question inviting anything the participant expected to discuss that was not asked.
6. Check every question to eliminate leading adjectives or yes/no traps.

## Output format
Return a Markdown interview guide with:
- `### Learning Objectives` (3 bullets)
- `### Opening Script` (3 lines)
- `### Core Questions & Probes` (numbered list of 6 to 8 questions with indented probes and minute marks)
- `### Closing Prompt` (1 question)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Questions focus on concrete past experiences rather than hypothetical opinions.
- [ ] No leading or double-barreled questions appear.
- [ ] Total pacing fits comfortably inside the requested session length.
- [ ] Opening script sets clear, respectful consent expectations.

## Avoid
- Pitching your idea or defending your product during the interview.
- Asking 'Would you use this?' or 'How much would you pay?' before understanding current habits.
- Packing two separate questions into one sentence.
