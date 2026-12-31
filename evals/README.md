# Evals

This folder holds test prompts for checking how well skills work and whether an agent picks the right skill. The files are original and are not loaded by agents, because they sit outside the `skills/` folders.

## Contents

```
evals/
├── README.md
├── selection/
│   └── prompts.json          23 prompts for checking skill selection
└── skills/<category>/<skill>.json   test cases for 12 skills, one per category
```

Each skill eval file covers one skill with 3 cases:

- `complete`: the prompt gives all the details the skill needs.
- `missing-input`: important details are missing, so the skill should ask or mark the gap with `[confirm ...]`.
- `edge`: an unusual request, or one the skill should decline or redirect.

Each case has a `prompt`, an `expected_output` summary and a list of `checks`. A check is a short statement that a reviewer or a model can mark as met or not met.

The selection set has four kinds of prompt:

- `direct`: names the task in the skill's own terms.
- `indirect`: describes the need without naming the task.
- `near-miss`: close to one skill but belongs to an overlapping skill.
- `none`: no skill in the library should be used. `expected_skills` is empty.

## Checking the Files

```bash
python3 scripts/check_evals.py .
python3 scripts/check_evals.py . --list
```

This checks that the JSON is valid, that every referenced skill exists, that each skill has 3 to 4 cases with prompts and checks, and that the selection set is well formed. It does not call a model.

## Running the Evals with a Model

1. Install the skills in the agent you want to test, for example by copying the skill folders into `.claude/skills/`.
2. For a skill eval, start a new session and send each case's `prompt`. Save the response.
3. Compare the response with each item in `checks`. Record met or not met, and note anything unexpected.
4. For the selection set, install all 100 skills, start a new session for each prompt, and record which skill the agent used, if any. Compare it with `expected_skills`.
5. After changing a skill, run its cases again and compare the results with the earlier run.

Results depend on the model and the agent, so record the agent, the model and the date with each run. No results are stored in this repository.
