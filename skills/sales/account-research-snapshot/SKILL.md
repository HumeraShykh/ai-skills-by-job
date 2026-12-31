---
name: account-research-snapshot
description: "Organises pasted public facts about a target company, such as website copy, news, job postings and public profiles, into a one-page pre-call briefing with likely priorities, relevant observations and open questions. Use when preparing tailored outreach or a sales or partnership call."
license: MIT
metadata:
  version: "1.0.0"
---

# Account Research Snapshot

## When to use
- You have a call or outreach planned with a company and need a quick briefing.
- Research notes are scattered across tabs and need organising.
- You want to personalise outreach based on public information.

## Inputs to ask for
1. Public information about the company, pasted as text with sources.
2. Your product or service and what you offer.
3. Purpose of the call or outreach.
4. Known contacts and their roles.

## Steps
1. Separate facts from assumptions, and keep source notes for each fact.
2. Summarise what the company does, who it serves and how it makes money.
3. Note recent changes, such as new products, locations, hiring or leadership.
4. Infer likely priorities cautiously, labelling them as hypotheses.
5. Identify observations relevant to your offer.
6. Prepare open questions to confirm hypotheses during the call.
7. Avoid personal information about individuals beyond their professional role.
8. List gaps in research.

## Output format
Return a Markdown briefing with:
- `### Company Overview` (2 to 3 sentences)
- `### Recent Signals` table: `Signal | Source | Possible Relevance`
- `### Likely Priorities` (bullets, labelled as hypotheses)
- `### Questions for the Call` (bullets)
- `### Research Gaps` (bullets)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Facts are separated from hypotheses.
- [ ] Sources are noted.
- [ ] Questions help confirm priorities.
- [ ] Only professional public information is used.

## Avoid
- Presenting guesses as facts.
- Collecting private personal information.
- Using information gathered against a site's terms.
- Writing generic briefings that ignore the supplied facts.
- Missing details (account research snapshot): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Discovery Call Prep Sheet](../discovery-call-prep-sheet/SKILL.md) (to prepare the call agenda and questions); [Cold Outreach Email Writer](../cold-outreach-email-writer/SKILL.md) (to write the first email).
