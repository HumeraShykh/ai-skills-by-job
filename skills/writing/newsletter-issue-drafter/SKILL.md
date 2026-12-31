---
name: newsletter-issue-drafter
description: "Drafts a focused email newsletter issue with subject line options, preview text, a main story, short secondary items and one clear call to action, sized for quick reading. Use when preparing a weekly or monthly newsletter, or when past issues felt scattered or too long."
license: MIT
metadata:
  version: "1.0.0"
---

# Newsletter Issue Drafter

## When to use
- A regular newsletter issue is due and you have notes but no draft.
- Past issues covered too many topics and readers did not click.
- You want subject lines and preview text that describe the issue honestly.

## Inputs to ask for
1. The audience and the purpose of the newsletter.
2. The main topic or story for this issue, with key details.
3. Secondary items, links or announcements to include.
4. The one action readers should take, and tone preferences.

## Steps
1. Choose one main story for the issue. If several topics compete, pick the one most useful to readers now and move others to short items.
2. Write three subject lines under about 50 characters that describe the content accurately, without false urgency.
3. Write preview text that adds detail to the subject line instead of repeating it.
4. Open with a short greeting or lead-in that gets to the main story quickly.
5. Write the main story in short paragraphs, focusing on what readers can use.
6. Add two to four secondary items, each with a one or two sentence summary and a link label.
7. Use one primary call to action, repeated at most twice, with a label that says what happens next.
8. Check length: most issues should be readable in a few minutes on a phone.

## Output format
Return a Markdown issue draft with:
- `### Subject Line Options` (3 bullets with character counts)
- `### Preview Text`
- `### Newsletter Body` (opening, main story, secondary items, call to action, sign-off)
Target length: 250 to 450 words.

## Quality checklist
- [ ] The issue has one clear main story.
- [ ] Subject lines describe the content honestly.
- [ ] Preview text complements the subject line.
- [ ] There is one primary call to action.
- [ ] Paragraphs are short enough for phone reading.

## Avoid
- Writing subject lines that promise something the issue does not deliver.
- Giving every item equal space so nothing stands out.
- Adding several competing calls to action.
- Using fake urgency or scarcity.
- Missing details (newsletter issue drafter): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
