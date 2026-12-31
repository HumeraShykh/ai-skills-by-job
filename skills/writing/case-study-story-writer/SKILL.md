---
name: case-study-story-writer
description: "Turns raw client project notes into a clear challenge, approach and outcome case study, using only supplied facts, with results and a slot for an approved client quote. Use when showcasing real client work on a website, portfolio, proposal or sales deck."
license: MIT
metadata:
  version: "1.0.0"
---

# Case Study Story Writer

## When to use
- A finished client project should become a portfolio case study.
- Project notes exist but the story of problem, work and outcome is unclear.
- A proposal needs a short, factual example of similar past work.

## Inputs to ask for
1. Client or project background, and permission to name the client.
2. The challenge or goal the client had before the work.
3. What was done, including key decisions and deliverables.
4. Outcomes, with real figures only if available, and any approved client quote.

## Steps
1. Check permission first. If the client cannot be named, use a description such as a regional bakery.
2. Separate facts from impressions in the notes, and use only facts.
3. Write the challenge from the client's point of view, including what was at stake.
4. Describe the approach as three to five decisions or actions, explaining why each mattered.
5. Report outcomes with the figures supplied. If no figures exist, describe observable changes, such as a new booking process, without inventing numbers.
6. Insert the client quote only if supplied and approved; otherwise add a clearly marked quote slot.
7. Write a short summary at the top for readers who skim.
8. End with a relevant next step, such as contacting the business about similar work.

## Output format
Return a Markdown case study with:
- `### Title`
- `### Summary` (2 sentences)
- `### The Challenge`
- `### The Approach` (3 to 5 bullets)
- `### The Outcome`
- `### Client Quote` (approved quote or a marked slot)
- `### Next Step` (1 sentence)
Target length: 250 to 450 words.

## Quality checklist
- [ ] Client naming follows the permission status.
- [ ] Every claim comes from the supplied notes.
- [ ] The approach explains decisions, not just a list of tasks.
- [ ] Outcomes use real figures or observable changes.
- [ ] Quotes are approved or clearly marked as a slot.

## Avoid
- Inventing percentages, revenue or client praise.
- Naming a client who has not agreed to be featured.
- Describing the work as a list of services without the client's problem.
- Using dramatic language that overstates the outcome.
- Missing details (case study story writer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
