---
name: landing-page-section-planner
description: "Plans a section-by-section outline for one landing page, giving each section a job, draft heading, content and one call to action. Use when starting a product, service, event or signup page before writing copy."
license: MIT
metadata:
  version: "1.0.0"
---

# Landing Page Section Planner

## When to use
- A new landing page needs its structure agreed before writing.
- An existing page feels long or scattered and needs reordering.
- A designer or developer needs an outline before layout.

## Inputs to ask for
1. The offer and the one action visitors should take.
2. The audience and where they arrive from (ad, email, search, social).
3. Proof you actually have: testimonials, examples, numbers, credentials.
4. Common doubts or objections.

## Steps
1. Write the page goal as one action; if two compete, make the secondary one a text link.
2. Match the opening to the traffic source: ad visitors should see the promise they clicked.
3. List what visitors must know before acting: what it is, who it is for, cost, trust, next step.
4. Turn each question into a section with one job, merging sections that overlap.
5. Place proof beside the claim it supports, using only supplied proof; mark gaps as [add real testimonial].
6. Order sections by decision: promise, relevance, offer, proof, objections, action.
7. Repeat the primary call to action after the offer and at the end, with the same label.
8. Cut sections that do not help the decision, such as company history.

## Output format
Return a Markdown page plan with:
- `### Page Goal` (1 sentence naming the primary action)
- `### Section Plan` table: `Order | Section | Job on the Page | Draft Heading | Content Needed`
- `### Calls to Action` (label and placements)
- `### Content to Collect` (missing proof or details, or "None")
Target length: 220 to 400 words.

## Quality checklist
- [ ] The page has one primary action, repeated with the same label.
- [ ] Each section answers a specific visitor question.
- [ ] Proof sits near the claim it supports and is never invented.
- [ ] The opening matches the promise of the traffic source.
- [ ] Sections that do not support the decision are removed.

## Avoid
- Planning sections by habit (hero, features, footer) without tying them to visitor questions.
- Giving equal weight to several competing calls to action.
- Filling proof sections with placeholder praise presented as real.
- Writing final polished copy when an outline was requested.
- Missing details (landing page section planner): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
