---
name: search-ad-copy-variants
description: "Writes responsive search ad assets for Google Ads or Microsoft Advertising, with headlines up to 30 characters and descriptions up to 90 characters, varied across benefits, features, proof and calls to action, with character counts. Use when launching a new ad group or refreshing search ad copy for a specific keyword theme."
license: MIT
metadata:
  version: "1.0.0"
---

# Search Ad Copy Variants

## When to use
- A new search ad group needs headlines and descriptions.
- Existing ads have repetitive headlines or low ad strength.
- You want ad copy that matches a specific keyword theme and landing page.

## Inputs to ask for
1. Keyword theme and ad group.
2. Product or service details, offers and proof.
3. Landing page content.
4. Brand rules or words to avoid.

## Steps
1. Identify the keyword theme and the search intent.
2. Write headlines up to 30 characters, including keyword-focused, benefit, feature, proof and call-to-action headlines.
3. Write descriptions up to 90 characters that expand on the offer.
4. Make headlines distinct so combinations read well.
5. Match claims to the landing page.
6. Avoid excessive capitalisation, repeated punctuation and unsupported claims.
7. Provide character counts.
8. Suggest pinning only when necessary, such as for required legal text.

## Output format
Return a Markdown ad set with:
- `### Headlines` table: `Headline | Characters | Type`
- `### Descriptions` table: `Description | Characters`
- `### Notes` (bullets)
Target length: 200 to 420 words.

## Quality checklist
- [ ] Headlines are 30 characters or fewer.
- [ ] Descriptions are 90 characters or fewer.
- [ ] Headlines vary by type.
- [ ] Claims match the landing page.

## Avoid
- Exceeding character limits.
- Repeating the same headline with minor changes.
- Using unsupported superlatives.
- Pinning many headlines, which limits combinations.
- Missing details (search ad copy variants): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Paid Social Ad Angles](../paid-social-ad-angles/SKILL.md) (for paid social ads on Meta, LinkedIn or Pinterest).
