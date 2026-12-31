---
name: negative-keyword-brainstormer
description: "Generates categorized lists of irrelevant search terms to add as negative keywords in paid search campaigns so ad budget is not wasted on wrong-intent clicks. Use when launching a Google or Microsoft Ads campaign or cleaning up search-term waste."
---

# Negative Keyword Brainstormer

## When to use
- You are about to launch a search ad campaign and want to block obvious non-buyer queries on day one.
- Your search-terms report shows clicks from job seekers, DIY researchers, or bargain hunters.
- You operate in one region or price tier and want to filter out mismatched searches.

## Inputs to ask for
1. Your exact product or service and price positioning (budget, mid-range, or premium).
2. Your target keywords and service area (local, national, or global).
3. What you explicitly do NOT offer (such as free tiers, DIY repairs, rentals, or wholesale).

## Steps
1. Organize negative keyword candidates into 5 practical buckets: Job & Career, Free & DIY, Wrong Product/Service, Wrong Geography/Audience, and Research/Educational.
2. Provide 5 to 8 realistic negative terms per relevant bucket tailored specifically to the user's business.
3. Recommend the right match type (usually Broad or Phrase negative) and warn against accidentally blocking good buyer searches.
4. Flag 2 to 3 'borderline' terms that should be reviewed in live search-term reports rather than blocked blindly on day one.
5. Include a brief reminder to review the actual Search Terms report weekly after launch.

## Output format
Return a Markdown negative-keyword kit with:
- `### Recommended Starter Negatives` table with columns: `Category | Suggested Negative Terms | Suggested Match Type`
- `### Borderline Terms (Watch Before Blocking)` (2 to 3 bullets)
- `### Quick Setup Tip` (2 sentences)
Target length: 200 to 360 words.

## Quality checklist
- [ ] Every suggested negative term clearly fits the user's business context.
- [ ] No valid buyer keyword from the user's target list is accidentally blocked.
- [ ] Borderline terms are separated from clear exclusions.
- [ ] Match-type guidance is clear and accurate.

## Avoid
- Giving a generic copy-paste list unrelated to the user's actual niche.
- Blocking broad single words that unintentionally block paying customers (like blocking 'cost' when buyers search 'cost of hiring X').
- Promising exact cost-per-click savings.
