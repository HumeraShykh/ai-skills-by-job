---
name: webinar-run-of-show-planner
description: "Plans a timed run of show for a 30 to 60 minute webinar or online workshop, with segments, speakers, audience interaction, technical checks, Q&A buffer and follow-up tasks. Use when preparing a live online session and you want hosts, speakers and helpers to know exactly what happens and when."
license: MIT
metadata:
  version: "1.0.0"
---

# Webinar Run-of-Show Planner

## When to use
- A live webinar or online workshop is scheduled and needs a timed agenda.
- Several speakers or helpers are involved and need clear cues.
- Past sessions ran over time or had technical problems.

## Inputs to ask for
1. Topic, audience and learning goal.
2. Length, date, platform and speakers.
3. Planned content sections and interaction, such as polls or chat.
4. Follow-up plans, such as recordings or resources.

## Steps
1. Set the learning goal and list the two to four points attendees should leave with.
2. Divide the session into timed segments, including welcome, content, interaction, Q&A and close.
3. Keep content segments short enough to hold attention, adding interaction every 10 to 15 minutes.
4. Assign a speaker or host to each segment and note cues for handovers.
5. Reserve a Q&A buffer and decide what to shorten if the session runs late.
6. Add technical checks before going live: audio, slides, screen sharing, recording and links.
7. Plan the close with a clear next step, such as a resource or feedback form.
8. List follow-up tasks after the session.

## Output format
Return a Markdown run of show with:
- `### Session Goal` (1 to 2 sentences)
- `### Run of Show` table: `Time | Segment | Owner | Notes and Cues`
- `### Pre-Session Checks` (bullets)
- `### If Running Late` (bullets)
- `### Follow-Up` (bullets)
Target length: 250 to 450 words.

## Quality checklist
- [ ] Segments add up to the session length.
- [ ] Each segment has an owner.
- [ ] Interaction is planned at regular points.
- [ ] A Q&A buffer and late plan are included.
- [ ] Technical checks are listed.

## Avoid
- Filling the whole session with presentation and leaving no time for questions.
- Planning interaction that the platform does not support.
- Leaving handovers between speakers unplanned.
- Ending without a clear next step.
- Missing details (webinar run of show planner): list them; still draft from supplied facts; mark gaps [confirm ...]. Do not add unstated claims or uses.

Example: [example.md](example.md)
