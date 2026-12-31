---
name: local-business-profile-writer
description: "Writes an accurate, character-counted business description, structured service list, and helpful Q&A entries for local search listings like Google Business Profile or Apple Business Connect. Use when setting up or refreshing a local shop or service listing."
---

# Local Business Profile Writer

## When to use
- You opened a local business or clinic and want a clear Google Business Profile.
- Your current listing description is empty or stuffed with awkward city names.
- You want clear pre-filled Q&As answering parking, hours, and booking questions.

## Inputs to ask for
1. Business name, primary category, city/neighborhoods served, and storefront vs. service-area setup.
2. Top 4 to 8 services or products you offer.
3. 2 to 3 factual trust details (years open, certifications, languages spoken, or accessibility).
4. Common customer logistics questions (parking, walk-ins, estimates, or hours).

## Steps
1. Write a natural business description under 750 characters (front-loading the core service and city in the first 250 characters).
2. Format the top 5 to 8 services with plain names and 1-sentence descriptions (under 150 characters each).
3. Draft 4 to 5 factual Q&A pairs answering real customer logistics questions.
4. Check that every claim is strictly factual—no promotional prices, URLs, or ALL CAPS inside the profile description (which violate common listing guidelines).
5. Include a brief reminder to keep NAP (Name, Address, Phone) identical across the website and directories.

## Output format
Return a Markdown profile kit with:
- `### Business Description` (with exact character count, max 750)
- `### Service List` (table: `Service Name | Short Description`)
- `### Helpful Profile Q&As` (4 to 5 bold questions + concise answers)
- `### Consistency Reminder` (1 sentence)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Business description is under 750 characters with no URLs or promotional sales claims.
- [ ] Core service and location appear naturally in the first 250 characters.
- [ ] Service list uses plain terms local customers actually search.
- [ ] No fake reviews or keyword-stuffed business names are suggested.

## Avoid
- Adding extra keywords to the official business name field (risks listing suspension).
- Listing 25 distant suburbs the business does not genuinely serve.
- Putting temporary promo codes or URLs inside the main description.
