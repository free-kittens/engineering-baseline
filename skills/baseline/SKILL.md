---
name: baseline
description: The engineering baseline for projects built with GitHub and an AI assistant - twelve decisions (BL-01 to BL-12) with Learn, Practice and Lead levels, from pull requests and tests to deployments, secrets, observability and incidents. Use it to assess a repository against the baseline, plan the next steps, explain a decision, or pick which baseline-* skill to use. Triggers on "engineering baseline", "assess this repo", "self-assessment", "where are we on the baseline", "what should this project have", or starting a new project.
---

# The engineering baseline

The decisions, their reasons and their levels are in [references/decisions.md](references/decisions.md). Read it before assessing or explaining anything.

## Rules for using it

- **It's not a checklist.** Practice is the baseline for every decision. Lead is a goal only where the person says it matters. Don't push for Lead everywhere.
- **The person is accountable, not the AI.** Recommend, set up and check, but the person decides what is merged and which level a decision should be at. Never merge pull requests, move release tags or change repository rules without being asked.
- **Every recommendation has a reason.** Name the decision (BL-xx) and say what happens without it.

## Assessing a repository

1. Look at the evidence rather than asking: the repo's files, `.github/`, workflows, rulesets (`gh api repos/<owner>/<repo>/rulesets`), Dependabot settings, tags, releases and the README.
2. For each decision, give the level it's at today with the evidence, and say what's missing for the next level. Write "unknown" where the repo can't show it (backups, alerts, restores) and ask.
3. Ask the person which decisions should aim for Lead. Default to Practice.
4. Propose the next steps, smallest and most valuable first. For a new project, start with BL-01, BL-02 and BL-08, and BL-12 to keep them in place.
5. Offer to write the result to `BASELINE.md` in the repo, as a table of decision, goal, current level and next step, so the next assessment can compare.

## Which skill does what

| Decisions | Skill |
| --- | --- |
| BL-01, BL-03, BL-04, BL-06 | `baseline-repo`: create or adopt a repo, settings, rulesets, pinning, Dependabot, commits and releases |
| BL-02 | `baseline-testing` |
| BL-05 | `baseline-scanning` |
| BL-07 | `baseline-iac` |
| BL-08 | `baseline-secrets` |
| BL-09 | `baseline-observability` |
| BL-10, BL-11 | `baseline-recovery` |
| BL-12 | `baseline-ai-instructions` |
