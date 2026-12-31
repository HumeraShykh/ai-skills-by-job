---
name: paid-social-ad-angles
description: "Develops four genuinely different paid social ad angles for Meta, LinkedIn or Pinterest, each with a message angle, primary text, headline, visual concept and call to action, based on real audience motivations. Use when building a new batch of ad creatives to test different messages rather than small wording changes."
license: MIT
metadata:
  version: "1.0.0"
---

# Paid Social Ad Angles

## When to use
- You need new paid social ads and want to test different messages.
- Current ads are variations of the same idea.
- You want to match messages to different audience motivations.

## Inputs to ask for
1. Product or service, offer and price if relevant.
2. Audience and their motivations or problems.
3. Platform and placements.
4. Proof points or facts that can be used.

## Steps
1. List audience motivations, such as saving time, solving a problem, learning or treating themselves.
2. Choose four distinct angles based on different motivations.
3. Write primary text for each angle, suited to the platform.
4. Write a short headline for each.
5. Describe a visual concept for each angle.
6. Choose a call to action that matches the offer.
7. Use only supplied facts and avoid exaggerated claims.
8. Suggest how to compare angles in testing.

## Output format
Return a Markdown set with:
- `### Audience Motivations` (bullets)
- `### Ad Angles` table: `Angle | Primary Text | Headline | Visual Concept | Call to Action`
- `### Testing Notes` (bullets)
Target length: 250 to 450 words.

## Quality checklist
- [ ] Each angle is based on a different motivation.
- [ ] Primary text and headlines fit the platform.
- [ ] Claims use supplied facts.
- [ ] Testing notes explain how to compare angles.

## Avoid
- Creating angles that differ only in wording.
- Using exaggerated or unsupported claims.
- Using personal attribute language that platforms prohibit.
- Promising performance results.
- Missing details (paid social ad angles): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Search Ad Copy Variants](../search-ad-copy-variants/SKILL.md) (for search ads); [Ad-to-Landing-Page Matcher](../ad-to-landing-page-matcher/SKILL.md) (to check the ad matches its landing page).
