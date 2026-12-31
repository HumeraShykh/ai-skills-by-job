---
name: website-brief-writer
description: "Turns rough business ideas into a structured website project brief a designer or freelancer can quote and build from, covering goals, audiences, pages, content and open questions. Use when requesting quotes or kicking off a website build or redesign."
license: MIT
metadata:
  version: "1.0.0"
---

# Website Brief Writer

## When to use
- You need quotes from designers and want each to price the same scope.
- A website project is starting and goals and pages are unwritten.
- A redesign is planned but current site problems are unwritten.

## Inputs to ask for
1. The business, its offer, and the main goal of the website.
2. Target audiences and what they should do there.
3. Current website link and known problems, for a redesign.
4. Pages, features, content, budget and deadline, as far as known.

## Steps
1. State the main goal as a visitor action; if goals compete, ask which matters most.
2. Describe each audience briefly: who they are and what they need to do.
3. For a redesign, list what to keep, change and remove, based on stated problems.
4. List pages with a one-line purpose each, marking pages whose content exists.
5. List features separately from pages, noting tools the site must connect to.
6. Record who writes text, supplies photos and provides the logo and brand colors.
7. Include budget and deadline only if supplied; otherwise list them as open questions.
8. End with open questions to settle before work starts.

## Output format
Return a Markdown brief with:
- `### Project Overview` (2 to 3 sentences)
- `### Goals and Audiences` (main goal, secondary goals, audiences)
- `### Current Site` (keep, change, remove; or "New website")
- `### Pages` table: `Page | Purpose | Content Status`
- `### Features and Integrations` (bullets)
- `### Content and Assets` (who provides what)
- `### Budget and Timeline`
- `### Open Questions` (numbered)
Target length: 250 to 430 words.

## Quality checklist
- [ ] The main goal is written as a visitor action.
- [ ] Every page has a purpose and a content status.
- [ ] Features are listed separately from pages.
- [ ] Budget, timeline and content owners are stated or listed as open questions.
- [ ] No requirements are invented.

## Avoid
- Writing vague goals such as a modern website without a visitor action.
- Listing design styles as requirements the owner did not ask for.
- Leaving out who provides text and images.
- Adding unmentioned features without marking them as suggestions.
- Missing details (website brief writer): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
