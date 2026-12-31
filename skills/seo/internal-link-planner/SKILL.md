---
name: internal-link-planner
description: "Suggests logical internal link pairings and natural anchor text across a website's existing pages so visitors and search crawlers discover related content easily. Use when auditing a blog or small-business site with isolated pages."
---

# Internal Link Planner

## When to use
- You have 10 to 40 pages or blog posts that barely link to each other.
- Your most important service or product pages have very few internal links pointing to them.
- You want natural anchor text suggestions instead of generic 'click here' or spammy exact-match links.

## Inputs to ask for
1. A list of your site's existing page titles and URLs/slugs (8 to 40 pages).
2. Which 2 to 5 pages are your highest-priority money, service, or cornerstone pages.
3. Optional note on which pages currently get the most traffic.

## Steps
1. Map topical relationships across the provided URLs, spotting orphan or weakly linked pages.
2. Identify 8 to 15 high-value internal link pairings from relevant supporting articles to priority pages and between sibling guides.
3. Write natural, descriptive anchor text (2 to 5 words) that fits smoothly inside a normal sentence.
4. Specify roughly where on the source page each link belongs (intro, relevant section, or related-reading box).
5. Vary anchor text slightly so multiple pages do not all point with the exact same robotic phrase.
6. Flag any missing bridge pages if two topics have an obvious gap.

## Output format
Return a Markdown linking plan with:
- `### Recommended Internal Links` table with columns: `Source Page | Link To (Target) | Suggested Anchor Text | Placement Note`
- `### Priority Page Check` (2 to 3 bullets summarizing how priority pages are supported)
Target length: 220 to 380 words.

## Quality checklist
- [ ] Every source and target URL comes strictly from the user's supplied list.
- [ ] Anchor text is natural, descriptive, and varied.
- [ ] Priority pages receive contextual links from genuinely relevant pages.
- [ ] No irrelevant forced links are recommended.

## Avoid
- Inventing URLs that do not exist on the user's site.
- Using generic anchor text like 'read more' or 'this article'.
- Linking unrelated topics just to increase link counts.
