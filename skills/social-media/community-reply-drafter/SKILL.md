---
name: community-reply-drafter
description: "Writes thoughtful, human replies to social media comments, questions, compliments, complaints and criticism, matched to the situation and brand voice, with options for public and private follow-up. Use when managing comments on a brand, creator or community account and you want replies that are helpful without sounding robotic or defensive."
license: MIT
metadata:
  version: "1.0.0"
---

# Community Reply Drafter

## When to use
- Comments or questions need replies that fit the situation and tone.
- A critical or upset comment needs a calm, respectful response.
- Replies are starting to sound repetitive or automated.

## Inputs to ask for
1. The comment or message and its context.
2. Platform and brand voice.
3. Relevant facts, such as policies or product details.
4. Whether the issue should move to private messages.

## Steps
1. Identify the comment type: question, compliment, complaint, criticism, spam or sensitive issue.
2. Check the facts before answering questions or complaints.
3. Match tone to the situation: warm for compliments, clear for questions, calm and accountable for complaints.
4. For complaints, acknowledge the issue, avoid blame, and offer a next step, moving to private messages when personal details are needed.
5. For criticism, thank the person if appropriate, respond to the point, and avoid arguing.
6. Keep replies short and specific to the comment.
7. Flag spam, abuse or sensitive issues for moderation instead of replying.
8. Offer one or two reply options when tone could vary.

## Output format
Return a Markdown reply set with:
- `### Comment Type` (1 sentence)
- `### Suggested Reply`
- `### Alternative Reply` (optional)
- `### Private Follow-Up` (if needed)
- `### Notes` (bullets)
Target length: 150 to 380 words.

## Quality checklist
- [ ] The reply matches the comment type.
- [ ] Facts are checked or flagged.
- [ ] Complaints receive a calm next step.
- [ ] Spam or abuse is flagged for moderation.

## Avoid
- Copying the same reply under every comment.
- Arguing with critics in public.
- Asking for personal details in public comments.
- Replying to abusive comments instead of moderating them.
- Missing details (community reply drafter): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
