---
name: seasonal-sale-announcement
description: "Writes honest promotional copy for a seasonal or storewide sale across an announcement bar, launch email and short social caption, with clear dates, discounts and exclusions and without fake countdowns. Use when announcing a genuine holiday, clearance or anniversary sale."
license: MIT
metadata:
  version: "1.0.0"
---

# Seasonal Sale Announcement

## When to use
- A store is running a genuine seasonal or clearance sale.
- Sale announcements need consistent details across channels.
- You want promotional copy without pressure tactics.

## Inputs to ask for
1. Sale details: discount, products, start and end dates, exclusions.
2. Channels needed.
3. Tone.
4. Links.

## Steps
1. Confirm sale details and exclusions.
2. Write a short announcement bar.
3. Write a launch email with subject line and details.
4. Write a short social caption.
5. Keep dates, discounts and exclusions consistent.
6. Avoid fake countdowns or false urgency.
7. Flag missing details.

## Output format
Return a Markdown copy set with:
- `### Announcement Bar`
- `### Launch Email` (subject line, preview text, body)
- `### Social Caption`
- `### Details to Confirm` (missing sale details the owner must supply)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Sale details are consistent across channels.
- [ ] Exclusions are stated.
- [ ] No fake urgency is used.
- [ ] Missing details are flagged.

## Avoid
- Using fake countdown timers.
- Hiding exclusions.
- Exaggerating discounts.
- Writing misleading sale claims.
- Missing details (seasonal sale announcement): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
