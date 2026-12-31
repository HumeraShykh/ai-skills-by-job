---
name: navigation-menu-architect
description: "Organizes a website top menu, dropdowns, mobile menu and footer links around how visitors look for information, with plain labels and a clear primary action. Use when a menu feels crowded, visitors cannot find key pages, or a new site structure is being planned."
license: MIT
metadata:
  version: "1.0.0"
---

# Navigation Menu Architect

## When to use
- A top menu has grown crowded as pages were added.
- Visitors or clients cannot find services, prices or contact details.
- A new site needs its hierarchy and menu planned before design.

## Inputs to ask for
1. A list of existing or planned pages.
2. The main audiences and what each comes to do.
3. The primary action the site wants visitors to take.
4. Pages that must stay prominent, such as a booking or shop page.

## Steps
1. Group pages by visitor task, not internal departments, and rename staff-only labels.
2. Keep the top menu to five to seven items; move secondary pages into dropdowns or the footer.
3. Use dropdowns only for groups of three or more related pages; link a single child directly.
4. Use labels of one to three words; avoid vague labels like Solutions or More.
5. Show the primary action as a distinct button at the end of the menu.
6. Plan the mobile menu in desktop order, with expandable groups and the main action visible.
7. Put supporting links in the footer: policies, contact details, social profiles, demoted pages.
8. List pages to merge, rename or remove, each with a reason.

## Output format
Return a Markdown navigation plan with:
- `### Navigation Summary` (2 sentences)
- `### Top Menu` (ordered list; dropdown items indented under their parent)
- `### Mobile Menu` (order and behaviour)
- `### Footer Links` (grouped lists)
- `### Page Changes` table: `Page | Change | Reason` (Change is Rename, Merge, Move or Remove)
Target length: 220 to 400 words.

## Quality checklist
- [ ] Menu groups follow visitor tasks rather than internal structure.
- [ ] The top menu stays short, with secondary pages moved elsewhere.
- [ ] Labels are plain and specific.
- [ ] The primary action is easy to find on desktop and mobile.
- [ ] Every existing page is placed, merged or marked for removal.

## Avoid
- Creating dropdowns with only one item.
- Using clever labels that hide what a page contains.
- Dropping pages from the menu without saying where they move.
- Copying a competitor's menu without checking the site's own pages.
- Missing details (navigation menu architect): list them; still draft from supplied facts; mark gaps [confirm ...].

Example: [example.md](example.md)
