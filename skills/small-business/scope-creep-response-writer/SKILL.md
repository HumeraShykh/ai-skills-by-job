---
name: scope-creep-response-writer
description: "Drafts a polite, firm reply when a client asks for work outside the agreed project scope, restating what was agreed, explaining the impact and offering options such as an add-on quote, a swap or a later phase. Use when extra requests build up during a project and you want to protect scope while keeping the relationship positive."
license: MIT
metadata:
  version: "1.0.0"
---

# Scope Creep Response Writer

## When to use
- A client asks for extra work not included in the agreed scope.
- Small extra requests are adding up during a project.
- You want to respond without damaging the relationship.

## Inputs to ask for
1. The agreed scope and original request.
2. The new request.
3. Impact on time and cost.
4. Options you are willing to offer.

## Steps
1. Check the agreed scope to confirm the request is outside it.
2. Acknowledge the request positively.
3. Restate what was agreed.
4. Explain the impact of the new request on time or cost.
5. Offer options: add-on quote, swap with another item, or later phase.
6. Ask the client to choose an option.
7. Keep the tone collaborative.

## Output format
Return a Markdown reply with:
- `### Scope Check` (1 to 2 sentences)
- `### Reply Draft`
- `### Options Summary` table: `Option | What It Means | Impact`
Target length: 180 to 400 words.

## Quality checklist
- [ ] The reply confirms the request is outside scope.
- [ ] The agreed scope is restated clearly.
- [ ] Options are offered.
- [ ] The tone is polite and firm.

## Avoid
- Agreeing to extra work without discussing impact.
- Sounding annoyed or blaming the client.
- Inventing costs or timelines.
- Leaving the next step unclear.
- Missing details (scope creep response writer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
