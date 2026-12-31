# Launch Checklist (Recommendations Only)

Use this checklist after you create and push the `ai-skills-by-job` repository to GitHub. None of these settings have been applied automatically.

## 1. GitHub Repository Settings

- **Repository name:** `ai-skills-by-job` (Public)
- **Description (94 / 120 chars):**
  > 100 free, original AI skills (Claude Skills format) sorted by job, each with a worked example.
- **GitHub Topics (10):**
  `ai-skills`, `claude-skills`, `prompt-engineering`, `chatgpt-prompts`, `ai-agents`, `freelancing`, `marketing`, `seo`, `productivity`, `small-business`
- **Social Preview Image:** Go to **Settings > General > Social preview > Edit > Upload an image** and upload `assets/banner.png` (`1280×640`).
- **LinkedIn Image:** Attach `assets/overview.png` (`1080×1350`, portrait) to the LinkedIn launch posts. It shows all 12 roles and example skills on one playbook-style card grid.
- **GitHub Pages (Live Showcase):** Enable GitHub Pages from `/docs` after pushing (Settings > Pages, Source: Deploy from a branch, branch `main`, folder `/docs`, click Save — see [GitHub Pages docs](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)).
- **Demo GIF:** `assets/demo.gif` is embedded in the README under "Start Here in 60 Seconds". It can also be attached to launch posts as a short animated preview.
- **Category Headers:** Each category folder has its own `README.md` with a header image from `assets/categories/`. No extra GitHub setting is needed.
- **Pin on Profile:** Open your GitHub profile page, click **Customize your pins**, and pin `ai-skills-by-job` so visitors see it immediately.

## 2. Ready-to-Post Launch Texts

### LinkedIn Post 1 (1151 / 1,300 chars)

```text
I put together a free, open-source GitHub repo called ai-skills-by-job: 100 original AI skills sorted by real job tasks.

A lot of prompt libraries are either too generic ('act as a marketer') or buried in massive threads that are hard to reuse. I wanted something practical that a freelancer, marketer, small-business owner, online shop owner, student, or job seeker could actually open and run in under a minute.

Here is what is inside:
- 100 original skills across 12 categories (Website Design, Excel & Sheets, Writing, Marketing, Research, SEO, Social Media, Ads, Sales, Small Business, Online Shops, and CVs & Jobs)
- One folder per skill containing SKILL.md (structured steps, inputs to ask for, exact output format, and a quality checklist) plus a full worked example.md
- Built in the Claude Skills format for Claude Code and Claude.ai—and you can paste any SKILL.md straight into ChatGPT or Gemini too

Everything is MIT licensed and free to copy or adapt. If you try one out, I would genuinely love to hear which category is most useful or what practical task is still missing.

Link in the comments (or search ai-skills-by-job on GitHub).
```

### LinkedIn Post 2 (1017 / 1,300 chars)

```text
Most people do not need 500 clever prompts. They need 3 or 4 repeatable workflows for the tasks they actually do every week—like turning messy meeting notes into action items, debugging an Excel #N/A error, writing a polite scope-creep reply, or tightening resume bullets.

That is why I built ai-skills-by-job: a free MIT-licensed GitHub library of 100 original AI agent skills organized by job category.

Every single skill follows the same practical format:
1. When to use it (real everyday situations)
2. Exact details the AI should ask you for before guessing
3. Step-by-step instructions
4. A defined output layout (tables, checklists, or concise copy)
5. Common mistakes to avoid—plus a complete worked example

You can drop any folder into Claude Code (~/.claude/skills/), upload it as a custom skill in Claude.ai, or paste SKILL.md into any AI chat.

No paywall, no newsletter gate, no hype—just 100 clean, plain-English skills you can bookmark and tweak for your own work. Happy to take PRs and suggestions!
```

### X Post 1 (277 / 280 chars)

```text
Built ai-skills-by-job: 100 free, original AI skills (Claude Skills format) sorted across 12 everyday job categories—writing, Excel/Sheets, SEO, sales, online shops, CVs & more. Each folder has a structured SKILL.md + full worked example. MIT licensed. Copy one folder and run.
```

### X Post 2 (271 / 280 chars)

```text
Tired of vague one-line prompts? I released 100 original, plain-English AI skills sorted by job on GitHub (ai-skills-by-job). Works in Claude Code, Claude.ai custom skills, or pasted into ChatGPT/Gemini. Free, MIT licensed, and every skill includes a real worked example.
```

### Reddit Post for r/ClaudeAI

Follows r/ClaudeAI's self-promotion guidelines (sharing a free, educational open-source resource like a community member, explaining how it works, inviting feedback, with no hype or guaranteed claims). Always double-check current subreddit rules and pick the matching showcase/resource flair before posting.

```markdown
**Title:** I built a free, MIT-licensed library of 100 original Claude Skills sorted by job (each with a worked example)

**Body:**
Hi r/ClaudeAI,

I wanted to share an open-source repository I put together called **ai-skills-by-job**—a library of 100 original, plain-English AI skills in the Claude Skills format, organized across 12 practical job categories (Website Design, Excel & Sheets, Writing, Marketing, Research, SEO, Social Media, Ads, Sales, Small Business, Online Shops, and CVs & Jobs).

**Why I built it:**
I noticed many people outside software engineering—freelancers, small-business owners, marketers, shop owners, students, and job seekers—want repeatable workflows in Claude Code or Claude.ai, but most public examples are either very technical or vague one-liners. I wrote each skill from scratch to follow one predictable structure so Claude asks for missing details upfront instead of guessing.

**How each skill is structured:**
- `SKILL.md` with clean YAML frontmatter (`name` and `description`), When to use, Inputs to ask for, concrete Steps, exact Output format, Quality checklist, and Avoid list.
- `example.md` with a realistic input and full sample output so you can inspect what the skill produces before installing it.

**How to use one:**
- **Claude Code:** Copy a skill folder into `~/.claude/skills/` (personal) or `.claude/skills/` (project).
- **Claude.ai:** Zip a skill folder and upload it as a custom skill per Anthropic's Skills docs.

Everything is MIT licensed and free to modify. I would really appreciate honest feedback from the community—especially on whether any skill instructions can be made sharper, or which everyday workflows you would add next.

*(Pre-post check: verify current r/ClaudeAI sidebar rules and select the appropriate showcase/resource flair before posting.)*
```
