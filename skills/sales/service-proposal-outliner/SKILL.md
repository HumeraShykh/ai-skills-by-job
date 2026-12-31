---
name: service-proposal-outliner
description: "Structures a clear client proposal with project goals, deliverables, scope boundaries, timeline, pricing table, assumptions and next steps, using only agreed details and flagging gaps. Use when turning a discovery call into a written proposal that clients can review and approve."
license: MIT
metadata:
  version: "1.0.0"
---

# Service Proposal Outliner

## When to use
- A discovery call went well and the client expects a written proposal.
- Past proposals led to confusion about scope or pricing.
- You need a consistent proposal structure.

## Inputs to ask for
1. Client goals and context from discovery.
2. Proposed deliverables and scope.
3. Timeline and pricing.
4. Terms, assumptions and exclusions.

## Steps
1. Summarise the client's goals in their words.
2. Describe the proposed approach briefly.
3. List deliverables clearly.
4. State what is out of scope.
5. Outline timeline and milestones.
6. Create a pricing table with items, quantities and totals as supplied.
7. List assumptions and client responsibilities.
8. State next steps and proposal validity if provided.
9. Flag missing details.

## Output format
Return a Markdown proposal outline with:
- `### Project Summary`
- `### Goals`
- `### Deliverables`
- `### Out of Scope`
- `### Timeline`
- `### Pricing` table: `Item | Details | Price`
- `### Assumptions`
- `### Next Steps`
- `### Details to Confirm`
Target length: 250 to 500 words.

## Quality checklist
- [ ] Goals reflect the discovery conversation.
- [ ] Deliverables and exclusions are clear.
- [ ] Pricing uses supplied figures.
- [ ] Missing details are flagged.

## Avoid
- Inventing prices or timelines.
- Leaving scope boundaries vague.
- Promising outcomes beyond the work.
- Using legal terms without review.
- Missing details (service proposal outliner): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
