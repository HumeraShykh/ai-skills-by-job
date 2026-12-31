---
name: ad-creative-brief-writer
description: "Writes a one-page production brief for a designer or video editor creating paid ad assets, covering audience, single message, hook, format specs, message hierarchy, brand rules and deliverables. Use when handing off ad concepts so the creative team understands the goal and produces usable assets with fewer revision rounds."
license: MIT
metadata:
  version: "1.0.0"
---

# Ad Creative Brief Writer

## When to use
- You need ad images or videos produced by a designer or editor.
- Previous creative handoffs led to assets that missed the message or specs.
- Several ad variations are needed for testing.

## Inputs to ask for
1. Campaign goal, audience and platform.
2. The main message and offer.
3. Formats and sizes needed.
4. Brand guidelines, assets and deadline.

## Steps
1. State the campaign goal and audience.
2. Define one main message for the creative.
3. Describe the hook or first impression the ad should create.
4. List required formats, sizes, lengths and file types for each placement.
5. Set message hierarchy: what viewers should notice first, second and third.
6. Include brand rules, required elements and things to avoid.
7. List deliverables, variations for testing and deadline.
8. Add references only to explain style, not to copy.

## Output format
Return a Markdown brief with:
- `### Project Summary`
- `### Audience and Message`
- `### Formats and Specs` table: `Placement | Format | Size or Length`
- `### Message Hierarchy`
- `### Brand Rules and Avoid`
- `### Deliverables and Deadline`
Target length: 220 to 420 words.

## Quality checklist
- [ ] The brief has one main message.
- [ ] Specs are listed for each placement.
- [ ] Message hierarchy is clear.
- [ ] Deliverables and deadline are stated.

## Avoid
- Giving vague direction such as make it pop.
- Requesting many messages in one ad.
- Leaving out placement specs.
- Asking designers to copy other brands' ads.
- Missing details (ad creative brief writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
