---
name: ad-to-landing-page-matcher
description: "Audits message consistency between a paid ad and its destination landing page to spot mismatches in promises, pricing, headlines, or calls to action. Use when checking ad alignment before spending ad budget to prevent wasted clicks and bounce-offs."
---

# Ad-to-Landing-Page Matcher

## When to use
- Your ad gets clicks, but visitors bounce within seconds of hitting your landing page.
- You updated an ad offer or headline and forgot to check whether the landing page matches.
- You want a fast pre-launch QA check before turning on ad spend.

## Inputs to ask for
1. The exact ad copy (headline, primary text/description, and CTA button).
2. The landing page's above-the-fold text (headline, subheadline, button text, and key offer details).
3. What action counts as a conversion on the page.

## Steps
1. Compare the ad and landing page across 5 alignment checks: Core Promise, Specific Offer/Price, Audience Framing, CTA Continuity, and Next-Step Clarity.
2. Score each dimension as Aligned, Partial Mismatch, or Clear Mismatch.
3. Pinpoint any 'message drop' where the ad promises something (like a free quote, specific product, or discount) that is missing or buried on the landing page.
4. Provide exact, copy-paste replacement lines for either the landing page hero or the ad copy to close every gap.
5. List 1 quick friction check (load speed, popup blocking, or form length) to verify before launching.

## Output format
Return a Markdown audit with:
- `### Alignment Scoreboard` table with columns: `Check | Ad Says | Landing Page Says | Status`
- `### Recommended Copy Fixes` (numbered list of exact before/after edits)
- `### Pre-Launch Check` (2 short bullets)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Every mismatch cites exact wording from both the ad and landing page.
- [ ] Suggested fixes are concrete and ready to paste.
- [ ] No new offers or unverified claims are introduced.
- [ ] Audit stays focused on clarity and trust.

## Avoid
- Recommending a complete website rebuild when a 2-line hero edit fixes the mismatch.
- Ignoring price or free-shipping discrepancies between the ad and page.
- Giving vague advice like 'improve conversion rate'.
