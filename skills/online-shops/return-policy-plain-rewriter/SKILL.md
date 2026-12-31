---
name: return-policy-plain-rewriter
description: "Rewrites an online store's shipping, exchange or return policy into clear, scannable, customer-friendly English, keeping every condition and deadline exactly as written and flagging unclear points for the owner. Use when turning dense policy text into readable store pages; it is not legal advice."
license: MIT
metadata:
  version: "1.0.0"
---

# Return Policy Plain Rewriter

## When to use
- A store policy is hard for customers to understand.
- Customers often ask questions that the policy should answer.
- A policy needs clearer structure without changing its terms.

## Inputs to ask for
1. The current policy text.
2. Store type and customers.
3. Contact details for returns.
4. Any required wording to keep.

## Steps
1. Identify all conditions, deadlines, costs and exceptions.
2. Organise the policy into sections such as eligibility, time limits, condition of items, refunds and exchanges.
3. Rewrite in plain English, keeping terms exactly.
4. Use lists for conditions and steps.
5. Flag unclear or missing points for the owner to review.
6. Add a note that the rewrite is not legal advice and should be checked.

## Output format
Return a Markdown policy with:
- `### Plain-English Policy` (sections with short paragraphs or bullets)
- `### Points to Review` (bullets)
- `### Note` (not legal advice)
Target length: 200 to 450 words.

## Quality checklist
- [ ] All conditions and deadlines are preserved.
- [ ] Sections are easy to scan.
- [ ] Unclear points are flagged.
- [ ] The note says it is not legal advice.

## Avoid
- Changing policy terms.
- Removing exceptions.
- Giving legal advice.
- Adding conditions not in the original.
- Missing details (return policy plain rewriter): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Plain English Rewriter](../../writing/plain-english-rewriter/SKILL.md) (for other dense or jargon-heavy text).
