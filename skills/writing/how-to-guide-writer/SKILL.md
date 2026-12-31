---
name: how-to-guide-writer
description: "Writes a clear, step-by-step tutorial with prerequisites, numbered instructions, expected results, and troubleshooting tips. Use when creating help-center articles, onboarding guides, or customer walkthroughs."
---

# How-To Guide Writer

## When to use
- You need to explain a multi-step software or household workflow to a beginner.
- Customers keep getting stuck on step 3 of an outdated help article.
- You want to document a task once so you can share a link instead of repeating yourself.

## Inputs to ask for
1. Exact task the reader is trying to complete.
2. Reader's experience level (beginner, intermediate, or experienced).
3. Tools, accounts, or materials required before starting.
4. Key steps or rough notes of the process and any common gotchas.

## Steps
1. State the exact outcome and estimated time to complete in two lines.
2. List every prerequisite or material needed before step 1.
3. Write 5 to 8 numbered steps, keeping one action per step and starting each with a clear imperative verb.
4. Add a brief 'What you should see' check after tricky steps so readers know they are on track.
5. Include a short Troubleshooting section covering 2 to 3 common mistakes and quick fixes.
6. Verify that no step assumes hidden knowledge the user did not list.

## Output format
Return a Markdown guide with:
- `### Overview` (goal and estimated time)
- `### What You Need` (bulleted list)
- `### Step-by-Step Instructions` (numbered steps)
- `### Common Issues & Fixes` (2 to 3 bullets)
Target length: 220 to 400 words.

## Quality checklist
- [ ] Each numbered step contains one clear action.
- [ ] Prerequisites appear before step 1.
- [ ] Checkpoints help the reader verify progress.
- [ ] Troubleshooting addresses realistic beginner mistakes.

## Avoid
- Packing three separate clicks or actions into one long numbered step.
- Skipping basic setup steps because they feel obvious to an expert.
- Using vague instructions like 'configure the settings appropriately'.
