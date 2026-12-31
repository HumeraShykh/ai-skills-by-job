---
name: search-ad-copy-variants
description: "Writes strictly character-counted headlines (max 30 chars) and descriptions (max 90 chars) for responsive search ads on Google Ads or Microsoft Advertising. Use when launching a new ad group or testing fresh search ad angles."
---

# Search Ad Copy Variants

## When to use
- You are setting up a new Google Ads Responsive Search Ad and need 8 to 10 distinct headlines that fit the 30-character limit.
- Your current search ad headlines repeat the exact same phrase with minor tweaks.
- You want clear, honest ad copy aligned tightly with your target search terms and landing page.

## Inputs to ask for
1. Product or service offered and target location (if local).
2. 3 to 6 main target keywords for this ad group.
3. Key factual selling points (pricing, turnaround, free estimate, warranty, or hours).
4. Main action on the landing page (Book Call, Get Quote, Shop Now, or Download).

## Steps
1. Confirm the exact character limits: 30 characters max per Headline, 90 characters max per Description.
2. Write 9 distinct headlines grouped across 3 angles: Keyword Match (3), Specific Benefit/Fact (3), and Clear CTA/Trust (3).
3. Write 4 distinct descriptions under 90 characters that expand on the offer without repeating headline text verbatim.
4. Count and display the exact character count beside every single headline and description.
5. Check that any two headlines make sense when combined automatically in a responsive search ad.
6. Avoid trademarked competitor names, ALL CAPS shouting, or unverified superlatives ('#1 Best').

## Output format
Return a Markdown ad sheet with:
- `### Headlines (Max 30 Characters)` table: `Angle | Headline | Chars`
- `### Descriptions (Max 90 Characters)` table: `No. | Description | Chars`
- `### Pinning & Pairing Note` (2 short sentences)
Target length: 200 to 340 words.

## Quality checklist
- [ ] Every headline is 30 characters or fewer (including spaces).
- [ ] Every description is 90 characters or fewer (including spaces).
- [ ] No unverified '#1', 'guaranteed', or ALL CAPS claims appear.
- [ ] Headlines read cleanly in any combination.

## Avoid
- Writing 34-character headlines that get rejected in the ad dashboard.
- Using excessive exclamation points or misleading clickbait.
- Promising prices or perks that do not appear on the destination landing page.
