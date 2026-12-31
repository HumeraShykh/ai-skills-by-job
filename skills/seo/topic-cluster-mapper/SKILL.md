---
name: topic-cluster-mapper
description: "Organises one pillar page and several supporting articles around a core subject, assigning each page a search intent, scope and internal linking role, and orders them into a realistic publishing plan. Use when planning a focused content roadmap instead of publishing disconnected posts."
license: MIT
metadata:
  version: "1.0.0"
---

# Topic Cluster Mapper

## When to use
- You want to cover a subject thoroughly with a set of connected pages.
- Existing posts overlap or compete for the same queries.
- A small team needs a realistic content plan for the next few months.

## Inputs to ask for
1. The core subject and the audience.
2. Existing pages on the subject.
3. Keyword ideas or customer questions.
4. Publishing capacity, such as posts per month.

## Steps
1. Define the core subject and the audience's main goal.
2. Choose the pillar page: a broad guide covering the subject and linking to supporting pages.
3. List supporting topics from customer questions and keyword ideas, each with a distinct intent.
4. Check for overlap between topics and merge those that would compete.
5. Map existing pages to topics, marking which to update, merge or keep.
6. Plan internal links: pillar links to each supporting page, and supporting pages link back to the pillar and to related pages.
7. Order publishing by usefulness and dependencies, fitting the available capacity.

## Output format
Return a Markdown map with:
- `### Cluster Overview` (2 sentences)
- `### Pillar Page` (title, intent, scope)
- `### Supporting Pages` table: `Page Title | Intent | Scope | Existing, Update or New | Links To`
- `### Publishing Order` (numbered)
Target length: 220 to 420 words.

## Quality checklist
- [ ] Each supporting page has a distinct intent.
- [ ] Overlapping topics are merged.
- [ ] Existing pages are mapped.
- [ ] Internal links connect pillar and supporting pages.
- [ ] Publishing order fits capacity.

## Avoid
- Creating many thin pages for minor keyword variations.
- Letting supporting pages compete with the pillar.
- Planning more content than the team can produce.
- Promising ranking results.
- Missing details (topic cluster mapper): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Internal Link Planner](../internal-link-planner/SKILL.md) (to plan links between existing pages); [Search Intent Classifier](../search-intent-classifier/SKILL.md) (to group keywords by intent first).
