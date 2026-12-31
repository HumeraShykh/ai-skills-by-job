---
name: ad-to-landing-page-matcher
description: "Audits how well a paid ad and its landing page match in promise, offer, wording, audience, visuals and call to action, and recommends specific fixes to either side. Use when checking message consistency before launching ads or when visitors click ads but leave the landing page quickly."
license: MIT
metadata:
  version: "1.0.0"
---

# Ad-to-Landing-Page Matcher

## When to use
- An ad campaign gets clicks but few conversions.
- A new ad or landing page is ready and you want to check they match.
- Ads and landing pages were created by different people or at different times.

## Inputs to ask for
1. The ad text and creative description.
2. The landing page content or link description.
3. The campaign goal and audience.
4. Any performance notes.

## Steps
1. Identify the ad's main promise, offer and call to action.
2. Check whether the landing page headline repeats or clearly continues the ad's promise.
3. Compare offer details: price, discount, dates and conditions.
4. Check audience fit: does the page speak to the same people as the ad?
5. Compare visuals and tone.
6. Check that the call to action on the page matches the ad's action.
7. Look for distractions, such as extra navigation or competing offers.
8. Recommend fixes, noting whether to change the ad or the page.

## Output format
Return a Markdown audit with:
- `### Match Summary` (2 sentences)
- `### Match Check` table: `Element | Ad | Landing Page | Match | Fix`
- `### Priority Fixes` (numbered)
Target length: 200 to 420 words.

## Quality checklist
- [ ] The ad promise is compared with the landing page headline.
- [ ] Offer details are checked for consistency.
- [ ] Each fix says whether to change the ad or page.
- [ ] Fixes are prioritised.

## Avoid
- Judging design quality without checking message match.
- Recommending changes that make claims not supported by the offer.
- Ignoring differences in price or conditions.
- Promising conversion improvements.
- Missing details (ad to landing page matcher): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Landing Page Section Planner](../../website-design/landing-page-section-planner/SKILL.md) (to plan the landing page sections).
