---
name: ideal-customer-profile-builder
description: "Turns real customer observations, sales notes and enquiries into a practical customer profile covering goals, frustrations, triggers, decision factors and objections, separating evidence from assumptions. Use when clarifying who your marketing should speak to before writing ads, emails, posts or landing pages."
license: MIT
metadata:
  version: "1.0.0"
---

# Ideal Customer Profile Builder

## When to use
- Marketing messages feel generic because the target customer is not clearly defined.
- You have notes from customer conversations but no organised profile.
- A team or freelancer needs a shared picture of the customer before creating content.

## Inputs to ask for
1. The product or service and its price range.
2. Notes from customer conversations, enquiries, reviews or sales calls.
3. Examples of best-fit and poor-fit customers.
4. The marketing decision the profile should support.

## Steps
1. Collect evidence from the notes: phrases customers use, situations that led them to buy, and reasons they hesitated.
2. Separate evidence from assumptions, and label assumptions clearly.
3. Describe the best-fit customer by situation and needs rather than only demographics.
4. Identify triggers: events or problems that make the customer start looking.
5. List decision factors and objections, using the customer's own words where possible.
6. Describe poor-fit customers so marketing does not attract them.
7. Note where best-fit customers look for information.
8. End with messaging implications: which points to emphasise.

## Output format
Return a Markdown profile with:
- `### Profile Summary` (2 sentences)
- `### Best-Fit Customer` (situation, goals, frustrations)
- `### Triggers` (bullets)
- `### Decision Factors and Objections` table: `Factor or Objection | Evidence`
- `### Poor-Fit Customers` (bullets)
- `### Messaging Implications` (bullets)
- `### Assumptions to Check` (bullets)
Target length: 250 to 450 words.

## Quality checklist
- [ ] The profile is based on supplied customer evidence.
- [ ] Assumptions are labelled separately.
- [ ] Triggers and objections use customer language where available.
- [ ] Poor-fit customers are described.
- [ ] Messaging implications follow from the evidence.

## Avoid
- Inventing customer details, quotes or demographics.
- Describing customers with stereotypes.
- Creating several profiles when the evidence supports one.
- Ignoring poor-fit customers.
- Missing details (ideal customer profile builder): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Value Proposition Clarifier](../value-proposition-clarifier/SKILL.md) (to turn the profile into a clear message).
