---
name: plain-english-rewriter
description: "Rewrites dense, jargon-heavy or stiff text into clear everyday English, keeping every fact, condition and obligation intact and listing the main changes. Use when simplifying policies, technical notes, reports, forms or emails for a general audience."
license: MIT
metadata:
  version: "1.0.0"
---

# Plain English Rewriter

## When to use
- A policy, notice or technical note is hard for readers to understand.
- An email or report uses long sentences and jargon that slow readers down.
- A form or instruction needs simpler wording without changing its meaning.

## Inputs to ask for
1. The text to rewrite.
2. The intended readers and their familiarity with the topic.
3. Terms that must stay, such as legal names, product names or defined terms.
4. Length or format requirements.

## Steps
1. Identify the key message and any conditions, exceptions, deadlines or obligations that must survive the rewrite.
2. Replace jargon with everyday words, unless a term is required; if so, keep it and add a short explanation.
3. Split sentences longer than about 25 words, keeping one main idea per sentence.
4. Change passive constructions to active ones when the actor is known and matters.
5. Turn noun-heavy phrases into verbs, such as make a decision into decide.
6. Keep obligations precise: do not turn must into should, or may into will.
7. Use lists for steps or conditions that are hard to follow in a paragraph.
8. Compare the rewrite with the original to confirm no fact or condition changed, and list the main changes.

## Output format
Return a Markdown rewrite with:
- `### Rewritten Text`
- `### Main Changes` (3 to 5 bullets)
- `### Terms Kept or Explained` (bullets, or "None")
Target length: 180 to 400 words.

## Quality checklist
- [ ] All facts, conditions and deadlines from the original remain.
- [ ] Obligations keep their original strength.
- [ ] Sentences are shorter and use everyday words.
- [ ] Required terms are kept or explained.
- [ ] The main changes are listed.

## Avoid
- Removing conditions or exceptions to make text shorter.
- Changing the meaning of obligations or permissions.
- Talking down to readers with overly casual wording.
- Replacing precise technical terms that readers need to know.
- Missing details (plain english rewriter): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
Related skills: [Proofread and Tighten](../proofread-and-tighten/SKILL.md) (for grammar and wordiness in a finished draft); [Return Policy Plain Rewriter](../../online-shops/return-policy-plain-rewriter/SKILL.md) (for shop policies that must keep every condition).
