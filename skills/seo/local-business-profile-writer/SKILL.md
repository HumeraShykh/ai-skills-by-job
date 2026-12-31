---
name: local-business-profile-writer
description: "Writes an accurate business description, service list, product notes and question-and-answer entries for local listings, within common character limits and without keyword stuffing. Use when setting up or refreshing a local shop, studio or service listing on platforms such as Google Business Profile."
license: MIT
metadata:
  version: "1.0.0"
---

# Local Business Profile Writer

## When to use
- A local business listing is new or has an empty or outdated description.
- Customers ask the same questions that could be answered on the listing.
- A listing description is stuffed with keywords or includes claims that cannot be supported.

## Inputs to ask for
1. Business name, type, location and service area.
2. Main services or products, with prices if they should be shown.
3. What makes the business distinct, based on facts.
4. Common customer questions and answers.

## Steps
1. Confirm the core facts: business type, location, service area, opening details and main services.
2. Write a description that starts with what the business does and where, within about 750 characters.
3. Mention services and areas naturally, without repeating keywords or adding locations not served.
4. Avoid unverifiable claims, promotional language, links and phone numbers in the description if the platform discourages them.
5. Write short service descriptions that explain what is included.
6. Draft question-and-answer entries based on real customer questions, answered with facts.
7. Check character limits for each field.
8. List facts to confirm before publishing.

## Output format
Return a Markdown listing kit with:
- `### Business Description` (with character count)
- `### Service Descriptions` table: `Service | Description`
- `### Questions and Answers` (3 to 5 pairs)
- `### Facts to Confirm` (listing facts the owner should check before publishing)
Target length: 220 to 420 words.

## Quality checklist
- [ ] The description states what the business does and where.
- [ ] Character limits are respected.
- [ ] Keywords are used naturally.
- [ ] Answers use supplied facts only.

## Avoid
- Stuffing keywords or place names.
- Adding links, phone numbers or promotions where platforms discourage them.
- Inventing services, awards or reviews.
- Writing fake questions and answers posed as customers.
- Missing details (local business profile writer): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
