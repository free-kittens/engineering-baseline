# Engineering baseline

An engineering baseline for building projects with GitHub and an AI assistant like [Claude](https://claude.com/claude-code), written as [Claude Code skills](https://code.claude.com/docs/en/skills).

It's twelve decisions. Each one has a reason, what happens without it, and three levels: **Learn**, **Practice** and **Lead**. Practice is the baseline. Lead is for where it matters most to your project. Learn is where everyone starts.

The shape is borrowed from the engineering baselines that larger organizations use for their teams, and bent to fit one person, or a small group, building with an AI.

## The decisions

| | Decision | Skill |
| --- | --- | --- |
| BL-01 | All code lives in GitHub, every change is a pull request, and a person merges it | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-02 | Code comes with unit tests, and every pull request is tested before it can be merged | [baseline-testing](skills/baseline-testing/SKILL.md) |
| BL-03 | Everything a build depends on is pinned to a version that can't move | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-04 | Dependencies are updated continuously, in small pull requests | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-05 | What actually runs is scanned for known vulnerabilities | [baseline-scanning](skills/baseline-scanning/SKILL.md) |
| BL-06 | The history and the version numbers say what changed | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-07 | Infrastructure and deployments are code, planned before they're applied | [baseline-iac](skills/baseline-iac/SKILL.md) |
| BL-08 | Secrets stay out of the repo, the logs and the AI's context | [baseline-secrets](skills/baseline-secrets/SKILL.md) |
| BL-09 | What we create or change, we observe | [baseline-observability](skills/baseline-observability/SKILL.md) |
| BL-10 | Anything not in Git is backed up, and the way back has been tried | [baseline-recovery](skills/baseline-recovery/SKILL.md) |
| BL-11 | When something breaks, the people affected hear about it and what was learned is written down | [baseline-recovery](skills/baseline-recovery/SKILL.md) |
| BL-12 | The practices and the reasons are written down where the AI reads them | [baseline-ai-instructions](skills/baseline-ai-instructions/SKILL.md) |

The full decisions, with their reasons and levels, are in [skills/baseline/references/decisions.md](skills/baseline/references/decisions.md).

## You're accountable, not the AI

The skills help the AI follow the baseline: set up a repository, write the tests, pin the actions, add the telemetry. But the person building the project is responsible for making sure the decisions are followed. That means reading the diff, deciding what gets merged, and checking now and then which level each decision is actually at. The skills are written so the AI recommends and prepares, and leaves merging, releasing and changing the rules to you.

## Installing

Copy the skills you want into your personal skills folder, or into a project's `.claude/skills/`:

```sh
git clone https://github.com/free-kittens/engineering-baseline.git
cp -R engineering-baseline/skills/* ~/.claude/skills/
```

Then ask Claude to assess a repository against the engineering baseline, or to set up a new repository. The `baseline` skill explains the decisions and points to the others.

The guard hook in [skills/baseline-ai-instructions/hooks](skills/baseline-ai-instructions/hooks) stops the AI from merging pull requests, pushing to `main` and force pushing. Its skill says how to install it.

## Where to start

BL-01, BL-02 and BL-08: get the code into pull requests, let CI check them, and keep the secrets out. Most of the others get easier once those are in place, and BL-12 keeps them in place.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). This repository follows its own baseline: pull requests, Conventional Commits, pinned actions, Dependabot, tests for the hook, and a changelog.

## License

[MIT](LICENSE)
