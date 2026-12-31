<p align="center">
  <picture>
    <source srcset="assets/banner-animated.svg" type="image/svg+xml">
    <img src="assets/banner.png" alt="AI Skills by Job: 100 original Claude Skills, organised by role. Free to use." width="100%">
  </picture>
</p>

<p align="center">
  <strong>100 original Claude Skills, organised by role. Free to use.</strong><br>
  Copy one folder, get expert results.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-D97757?labelColor=141413" alt="License: MIT">
  <img src="https://img.shields.io/badge/Skills-100-D97757?labelColor=141413" alt="Skills: 100">
  <img src="https://img.shields.io/badge/Categories-12-D97757?labelColor=141413" alt="Categories: 12">
  <img src="https://img.shields.io/badge/PRs-welcome-D97757?labelColor=141413" alt="PRs: welcome">
  <a href="https://humerashykh.github.io/ai-skills-by-job/"><img src="https://img.shields.io/badge/Live_Site-Browse_Skills-D97757?style=flat-square&labelColor=141413" alt="Live Site: Browse Skills"></a>
</p>

A practical, open-source library of ready-to-use AI Agent Skills in the Claude Skills format, built for freelancers, marketers, small-business owners, online shop owners, students and job seekers. Each skill is a folder with clear instructions (`SKILL.md`) and a complete worked example (`example.md`).

## Start Here in 60 Seconds

<p align="center">
  <img src="assets/demo.gif" alt="Animated demo of the 60-second flow: 01 Pick the cold-outreach-email-writer folder from skills/sales, 02 Copy it into ~/.claude/skills/, 03 Describe the task in a chat panel, 04 Result shows the finished cold outreach email." width="100%">
</p>

1. **Claude Code:** Copy any skill folder (for example, `skills/writing/meeting-notes-to-action-items/`) into `~/.claude/skills/` to use it across all projects, or into `.claude/skills/` inside one project.
2. **Claude.ai:** Zip the skill folder and upload it as a custom skill, following Anthropic's official guide: [Use skills in Claude (Claude Help Center)](https://support.claude.com/en/articles/12512180-using-skills-in-claude).
3. **Any other AI (ChatGPT, Gemini and others):** Open the skill's `SKILL.md`, copy the full contents, and paste them at the start of a new chat.

## Install Options

| Method | Command | Result in testing |
| :--- | :--- | :--- |
| Claude Code plugin | `/plugin marketplace add HumeraShykh/ai-skills-by-job` then `/plugin install ai-skills-by-job@ai-skills-by-job` | Tested from GitHub with Claude Code 2.1.358: the marketplace was added from `HumeraShykh/ai-skills-by-job` and the plugin installed. `claude plugin details` listed 100 skills, and the installed copy contained 100 `SKILL.md` files. |
| Skills CLI | `npx skills add HumeraShykh/ai-skills-by-job` | Tested from GitHub with the CLI (version 1.13.1): it found all 100 skills in the nested category folders and copied all 100 skill folders, including `example.md`, into `.claude/skills/` for Claude Code. The copied files matched the repository. |
| GitHub CLI | `gh skill install HumeraShykh/ai-skills-by-job --agent claude-code --all` | `gh skill preview` showed a skill from the GitHub repository. Installing directly from GitHub with `gh skill install` could not be completed here because GitHub returned an API rate-limit error. `gh skill install --from-local` from a fresh clone of the repository copied all 100 skill folders, including `example.md`, into `.claude/skills/`. |
| Manual copy | Copy a skill folder into `~/.claude/skills/` | Tested locally: Claude Code 2.1.358 loaded all 100 skills placed in a project's `.claude/skills/` folder. |

Notes:

- The plugin manifest lists the 12 category folders, because Claude Code looks for skills one level below each listed folder. Without that list, a plugin install would find no skills.
- `gh skill install` adds tracking entries such as `metadata.local-path` or `metadata.github-repo` to the installed copy's frontmatter. The files in this repository are not changed.
- To install one skill with the Skills CLI, add `--skill meeting-notes-to-action-items`. To choose the agent, add `-a claude-code`, `-a codex`, `-a cursor`, `-a gemini-cli` or `-a opencode`.

### Compatibility

| Agent | Status |
| :--- | :--- |
| Claude Code | Verified: the plugin installed from GitHub reported 100 skills in Claude Code 2.1.358. Skills installed by the Skills CLI and by manual copy were loaded by Claude Code 2.1.358 in earlier local tests. |
| Codex, Cursor, Gemini CLI, OpenCode | The Skills CLI copied all 100 skills into the shared `.agents/skills/` folder used by these agents. The agents themselves were not run here. |
| Claude.ai, ChatGPT, Gemini apps | Use the zip upload or copy-and-paste steps above. Not tested in this round. |

## Browse by Role

<p align="center">
  <img src="assets/categories-carousel.svg" alt="Animated horizontal carousel cycling through all 12 job categories in AI Skills by Job" width="100%">
</p>

<table>
 <tr>
  <td align="center" width="33%">
    <a href="skills/website-design/"><img src="assets/icons/website-design.png" width="48" height="48" alt="Website Design icon"></a><br>
    <a href="skills/website-design/"><strong>Website Design</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Landing pages, navigation, color palettes, mobile layouts, forms and briefs</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/excel-and-sheets/"><img src="assets/icons/excel-and-sheets.png" width="48" height="48" alt="Excel & Sheets icon"></a><br>
    <a href="skills/excel-and-sheets/"><strong>Excel & Sheets</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Formulas, error fixes, data cleanup, pivot tables, trackers and KPI summaries</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/writing/"><img src="assets/icons/writing.png" width="48" height="48" alt="Writing icon"></a><br>
    <a href="skills/writing/"><strong>Writing</strong></a><br>
    <sub>10 skills</sub><br>
    <sub>Blog outlines, newsletters, case studies, guides, meeting notes and tighter copy</sub>
  </td>
 </tr>
 <tr>
  <td align="center" width="33%">
    <a href="skills/marketing/"><img src="assets/icons/marketing.png" width="48" height="48" alt="Marketing icon"></a><br>
    <a href="skills/marketing/"><strong>Marketing</strong></a><br>
    <sub>10 skills</sub><br>
    <sub>Value propositions, buyer profiles, webinars, referrals and email sequences</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/research/"><img src="assets/icons/research.png" width="48" height="48" alt="Research icon"></a><br>
    <a href="skills/research/"><strong>Research</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Interview scripts, theme extraction, source checks, market sizing and vendor scorecards</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/seo/"><img src="assets/icons/seo.png" width="48" height="48" alt="SEO icon"></a><br>
    <a href="skills/seo/"><strong>SEO</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Search intent, titles and metas, internal links, topic clusters and schema markup</sub>
  </td>
 </tr>
 <tr>
  <td align="center" width="33%">
    <a href="skills/social-media/"><img src="assets/icons/social-media.png" width="48" height="48" alt="Social Media icon"></a><br>
    <a href="skills/social-media/"><strong>Social Media</strong></a><br>
    <sub>10 skills</sub><br>
    <sub>LinkedIn posts, short video scripts, carousels, threads and content calendars</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/ads/"><img src="assets/icons/ads.png" width="48" height="48" alt="Ads icon"></a><br>
    <a href="skills/ads/"><strong>Ads</strong></a><br>
    <sub>6 skills</sub><br>
    <sub>Search ad copy, paid social angles, negative keywords and A/B test plans</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/sales/"><img src="assets/icons/sales.png" width="48" height="48" alt="Sales icon"></a><br>
    <a href="skills/sales/"><strong>Sales</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Discovery calls, outreach, follow-ups, proposals and renewal check-ins</sub>
  </td>
 </tr>
 <tr>
  <td align="center" width="33%">
    <a href="skills/small-business/"><img src="assets/icons/small-business.png" width="48" height="48" alt="Small Business icon"></a><br>
    <a href="skills/small-business/"><strong>Small Business</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>SOPs, client intake, scope replies, invoice reminders and quarterly goals</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/online-shops/"><img src="assets/icons/online-shops.png" width="48" height="48" alt="Online Shops icon"></a><br>
    <a href="skills/online-shops/"><strong>Online Shops</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Product descriptions, size guides, bundles, care emails and return policies</sub>
  </td>
  <td align="center" width="33%">
    <a href="skills/cvs-and-jobs/"><img src="assets/icons/cvs-and-jobs.png" width="48" height="48" alt="CVs & Jobs icon"></a><br>
    <a href="skills/cvs-and-jobs/"><strong>CVs & Jobs</strong></a><br>
    <sub>8 skills</sub><br>
    <sub>Resume bullets, cover letters, STAR stories, LinkedIn profiles and thank-you notes</sub>
  </td>
 </tr>
</table>

The full index of all 100 skills is in [CATEGORIES.md](CATEGORIES.md).

## Collection Overview

<p align="center">
  <img src="assets/overview.png" alt="Collection overview: 12 role cards listing example skills, with the one rule: Copy one folder. Get expert results." width="720">
</p>

## Live Showcase Site

Browse all 100 skills on the [AI Skills by Job showcase site](https://humerashykh.github.io/ai-skills-by-job/): a curved, slowly drifting carousel of the most popular skills, a searchable list of every skill, and one-click "Copy SKILL.md" buttons for each role.

<p align="center">
  <a href="https://humerashykh.github.io/ai-skills-by-job/"><img src="assets/site-preview.png" alt="Showcase site: curved 3D carousel of the most popular skills with Copy SKILL.md and GitHub buttons" width="820"></a>
</p>

## Most Popular Skills

1. **[Meeting Notes to Action Items](skills/writing/meeting-notes-to-action-items/SKILL.md)** — Extracts decisions, action items, owners, deadlines and open questions from rough meeting notes or transcripts, marking anything that was not agreed instead of guessing.
2. **[Formula Builder and Explainer](skills/excel-and-sheets/formula-builder-and-explainer/SKILL.md)** — Writes Excel or Google Sheets formulas from a plain-English goal, choosing suitable functions, handling blanks and errors safely, and explaining each part.
3. **[Resume Bullet Improver](skills/cvs-and-jobs/resume-bullet-improver/SKILL.md)** — Rewrites vague CV or resume bullets into clear action-and-result statements grounded strictly in the person's real experience, suggesting where real numbers could be added instead of inventing them.
4. **[Landing Page Section Planner](skills/website-design/landing-page-section-planner/SKILL.md)** — Plans a section-by-section outline for one landing page, giving each section a job, draft heading, content and one call to action.
5. **[SOP Procedure Writer](skills/small-business/sop-procedure-writer/SKILL.md)** — Turns a repeatable business routine into a clear standard operating procedure with purpose, owner, trigger, tools, numbered steps, quality checks and troubleshooting, written so a new team member can follow it.
6. **[Plain English Rewriter](skills/writing/plain-english-rewriter/SKILL.md)** — Rewrites dense, jargon-heavy or stiff text into clear everyday English, keeping every fact, condition and obligation intact and listing the main changes.
7. **[Product Description Writer](skills/online-shops/product-description-writer/SKILL.md)** — Writes clear, scannable online store product descriptions that combine practical benefits, accurate specifications, materials, sizing and care details, using only supplied product facts.
8. **[Service Proposal Outliner](skills/sales/service-proposal-outliner/SKILL.md)** — Structures a clear client proposal with project goals, deliverables, scope boundaries, timeline, pricing table, assumptions and next steps, using only agreed details and flagging gaps.
9. **[Search Intent Classifier](skills/seo/search-intent-classifier/SKILL.md)** — Groups a keyword list by search intent, such as informational, commercial investigation, navigational or transactional, notes mixed or unclear intent, and suggests a matching page type for each group.
10. **[LinkedIn Story Post Writer](skills/social-media/linkedin-story-post-writer/SKILL.md)** — Drafts a grounded first-person LinkedIn post built around a real lesson, project experience, mistake or workflow, with a clear opening line, short paragraphs, a takeaway and an optional discussion prompt.

## Example

Each skill includes a realistic input and a complete output, so you can see exactly what it produces before using it.

<details>
<summary>Full worked example: Meeting Notes to Action Items</summary>

# Example: Meeting Notes to Action Items

## Example input
Meeting: Website Refresh Check-in, April 8, 2026. Attendees: Priya, Dan, Mei.
Notes: Looked at homepage draft, everyone liked the cleaner header and shorter intro. Decided to drop the rotating slider and use one static hero photo. Dan will send 4 high-res team photos by Friday. Mei is updating the Services page copy, aiming for Tuesday. Priya asked if we should keep the newsletter popup, nobody was sure yet, will revisit next week. Need to ask hosting support about SSL renewal before launch (someone needs to take this).

## Example output
### Summary
The team reviewed the homepage draft on 8 April 2026 and agreed to replace the rotating slider with one static hero photo. Next steps cover team photos, Services page copy and an SSL renewal check, with the newsletter popup still undecided.

### Decisions Made
- Approved the cleaner homepage header and shorter intro.
- Replaced the rotating homepage slider with a single static hero photo.

### Action Items

| Action | Owner | Due Date |
| :--- | :--- | :--- |
| Send 4 high-resolution team photos | Dan | Friday, 10 April 2026 |
| Update the Services page copy | Mei | Tuesday, 14 April 2026 |
| Ask hosting support about SSL renewal before launch | Unassigned | No date given |

### Open Questions
- Should the newsletter popup stay on the refreshed site? To be revisited next week.
- Who will contact hosting support about the SSL renewal?

### Items to Confirm
- Owner for the SSL renewal check.
- Whether Mei's target of Tuesday, 14 April is a firm deadline.

</details>

## Why This Repo

- **Original writing:** Every skill and worked example was written from scratch in plain English, with no copied prompts and no filler.
- **Consistent, tested format:** Every `SKILL.md` follows the same structure: when to use it, inputs to ask for, concrete steps, exact output format, quality checklist and mistakes to avoid.
- **Sorted by real jobs:** Organised around the everyday tasks that freelancers, marketers, small-business owners, shop owners, students and job seekers actually handle.

## Star This Repo

If a skill saves you time, a star helps you find this repository again and helps others discover it.

## License and Author

Released under the [MIT License](LICENSE). Free to use, adapt and share for personal or commercial work.

Created and maintained by **Humera Shaikh**. Contributions and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

---

<p align="center">
  <a href="https://humerashykh.github.io/ai-skills-by-job/">Live Site</a> ·
  <a href="#install-options">Install</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="LICENSE">License</a> ·
  <a href="https://github.com/HumeraShykh/ai-skills-by-job/issues">Report an issue</a>
</p>

<p align="center">
  Made by <a href="https://github.com/HumeraShykh"><strong>Humera Shaikh</strong></a>
</p>

<p align="center">
  <sub>© 2026 Humera Shaikh · <a href="LICENSE">MIT License</a> · Not affiliated with Anthropic.<br>
  Icons by <a href="https://lucide.dev">Lucide</a> (ISC License) · v1.2.0</sub>
</p>
