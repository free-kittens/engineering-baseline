# Engineering baseline

An engineering baseline for building projects with an AI assistant, written as skills the assistant can follow.

It's twelve decisions. Each one has a reason, what happens without it, and three levels: **Learn**, **Practice** and **Lead**. Practice is the baseline. Lead is for where it matters most to your project. Learn is where everyone starts.

The shape is borrowed from the engineering baselines that larger organizations use for their teams, and bent to fit one person, or a small group, building with an AI.

## Any tools

The decisions are about practices, not products. They apply just as much to someone using Claude, GitHub, a small VPS provider and Grafana as to someone using ChatGPT, GitLab, Google Cloud and Honeycomb. Products are named only as examples, and any tool that does the same job counts. [tools.md](skills/baseline/references/tools.md) lists the terms the baseline uses, such as *change request* for a pull request or merge request, with common tools for each.

Where a skill needs commands or files, it has them for GitHub and GitLab, and says what to look for on other platforms.

## The decisions

| | Decision | Skill |
| --- | --- | --- |
| BL-01 | All code lives in a hosted Git repository, every change is a change request, and a person merges it | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-02 | Code comes with unit tests, and every change request is tested before it can be merged | [baseline-testing](skills/baseline-testing/SKILL.md) |
| BL-03 | Everything a build depends on is pinned to a version that can't move | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-04 | Dependencies are updated continuously, in small change requests | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-05 | What actually runs is scanned for known vulnerabilities, and dependency licenses are checked | [baseline-scanning](skills/baseline-scanning/SKILL.md) |
| BL-06 | The history and the version numbers say what changed | [baseline-repo](skills/baseline-repo/SKILL.md) |
| BL-07 | Infrastructure and deployments are code, planned before they're applied | [baseline-iac](skills/baseline-iac/SKILL.md) |
| BL-08 | Secrets stay out of the repo, the logs and the AI's context | [baseline-secrets](skills/baseline-secrets/SKILL.md) |
| BL-09 | What we create or change, we observe | [baseline-observability](skills/baseline-observability/SKILL.md) |
| BL-10 | Anything not in Git is backed up, and the way back has been tried | [baseline-recovery](skills/baseline-recovery/SKILL.md) |
| BL-11 | When something breaks, the people affected hear about it and what was learned is written down | [baseline-recovery](skills/baseline-recovery/SKILL.md) |
| BL-12 | The practices and the reasons are written down where the AI reads them | [baseline-ai-instructions](skills/baseline-ai-instructions/SKILL.md) |

The full decisions, with their reasons and levels, are in [decisions.md](skills/baseline/references/decisions.md). They're plain Markdown, so they're just as useful to read, paste into an assistant's instructions or adapt for a team as they are as skills.

## You're accountable, not the AI

The skills help the AI follow the baseline: set up a repository, write the tests, pin the CI components, add the telemetry. But the person building the project is responsible for making sure the decisions are followed. That means reading the diff, deciding what gets merged, and checking now and then which level each decision is actually at. The skills are written so the AI recommends and prepares, and leaves merging, releasing and changing the rules to you.

## Using it

Each skill is a folder with a `SKILL.md`, in the [Agent Skills](https://agentskills.io) format that several assistants read. Copy the skills into wherever your assistant loads skills from. For Claude Code:

```sh
git clone https://github.com/free-kittens/engineering-baseline.git
cp -R engineering-baseline/skills/* ~/.claude/skills/
```

Other people's skills go deeper on some subjects, such as [OllyGarden's OpenTelemetry skills](https://github.com/ollygarden/opentelemetry-agent-skills) for BL-09. [related-skills.md](skills/baseline/references/related-skills.md) lists them, and the baseline skills hand over to them when they're installed.

For other assistants, see their documentation on skills, or point the assistant at `skills/baseline/SKILL.md` from your `AGENTS.md`. Then ask it to assess a repository against the engineering baseline, or to set up a new one. The `baseline` skill explains the decisions and points to the others.

The guard hook in [skills/baseline-ai-instructions/hooks](skills/baseline-ai-instructions/hooks) stops an assistant from merging change requests, pushing to `main` and force pushing. It's written for Claude Code's hooks and can be called from other assistants that have pre-command hooks. Branch protection on the code host does the same job for every assistant.

## Where to start

BL-01, BL-02 and BL-08: get the code into change requests, let CI check them, and keep the secrets out. Most of the others get easier once those are in place, and BL-12 keeps them in place.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). This repository follows its own baseline: pull requests, Conventional Commits, pinned actions, Dependabot, tests for the hook, and a changelog. Examples and templates for more platforms are welcome, and so are suggestions for related skills.

## License

[MIT](LICENSE)
