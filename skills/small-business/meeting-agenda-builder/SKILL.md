---
name: meeting-agenda-builder
description: "Creates a tight, time-boxed meeting agenda with clear outcomes, required pre-reads, topic owners, and decision slots. Use when preparing for any team or client meeting so discussions stay on track and finish on time."
---

# Meeting Agenda Builder

## When to use
- Recurring team meetings keep running 15 minutes over without clear decisions.
- You want attendees to arrive prepared instead of spending 10 minutes reading updates live.
- You need a clean agenda to paste into a calendar invite 24 hours before a call.

## Inputs to ask for
1. Meeting title, total duration (for example, 30 or 45 minutes), and attendees.
2. The 1 to 3 concrete outcomes or decisions needed by the end of the meeting.
3. Topics to discuss (rough list) and any pre-read links or docs.

## Steps
1. State the meeting's single overarching Goal and concrete Decisions Needed right at the top.
2. Separate pure status updates (move to async pre-read if possible) from live discussion and decision items.
3. Allocate exact minutes to each topic so the sum matches the meeting length—including a 3-to-5-minute wrap-up buffer for action items.
4. Assign one clear Owner per agenda item so someone leads each segment.
5. Include a brief 'Prep Before We Meet' line so everyone arrives ready.

## Output format
Return a Markdown calendar-ready agenda with:
- `### Meeting Snapshot` (Goal, Duration, Decisions Needed)
- `### Prep Before We Meet` (1 to 2 bullets)
- `### Timed Agenda` table with columns: `Time | Topic | Owner | Purpose (Inform / Discuss / Decide)`
- `### Wrap-Up Rule` (1 sentence)
Target length: 180 to 300 words.

## Quality checklist
- [ ] Time allocations add up accurately to the total meeting duration.
- [ ] Every agenda item has a named owner and clear purpose.
- [ ] At least 3 to 5 minutes are reserved at the end to confirm action items.
- [ ] Agenda pastes cleanly into a Google Calendar or Outlook invite.

## Avoid
- Writing vague agenda items like 'Marketing update' with no purpose or time cap.
- Packing 10 heavy decisions into a 30-minute slot.
- Forgetting to assign who leads each topic.
