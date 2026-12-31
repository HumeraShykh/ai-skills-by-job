---
name: internal-link-planner
description: "Suggests useful internal links between a website's existing pages, with descriptive anchor text, placement and priority, and flags orphan pages and links that compete with each other. Use when auditing a blog or small-business site where related pages are not connected or important pages are hard to reach."
license: MIT
metadata:
  version: "1.0.0"
---

# Internal Link Planner

## When to use
- Related articles or service pages do not link to each other.
- Important pages receive few internal links or are only reachable from the menu.
- Existing links use vague anchor text such as click here.

## Inputs to ask for
1. A list of pages with titles and short descriptions or URLs.
2. The most important pages for visitors or the business.
3. Existing internal links, if known.
4. Site structure notes, such as categories.

## Steps
1. Group pages by topic or visitor journey.
2. Identify important pages and check how many relevant pages link to them.
3. Find orphan pages with no internal links from other content.
4. Suggest links where the target genuinely helps the reader of the source page.
5. Write anchor text that describes the target page, using natural variations.
6. Suggest placement within relevant body text rather than only at the end.
7. Avoid adding so many links that they distract from reading.
8. Prioritise links by usefulness to readers and importance of the target page.

## Output format
Return a Markdown plan with:
- `### Link Review` (2 sentences)
- `### Suggested Links` table: `Priority | Source Page | Target Page | Anchor Text | Placement`
- `### Orphan or Underlinked Pages` (bullets)
Target length: 200 to 400 words.

## Quality checklist
- [ ] Each suggested link helps the reader of the source page.
- [ ] Anchor text describes the target page.
- [ ] Orphan or underlinked pages are identified.
- [ ] Links are prioritised.

## Avoid
- Adding links only to pass ranking signals without reader value.
- Using the same exact-match anchor everywhere.
- Linking unrelated pages.
- Overloading pages with links.
- Missing details (internal link planner): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Topic Cluster Mapper](../topic-cluster-mapper/SKILL.md) (to plan a pillar and supporting articles).
