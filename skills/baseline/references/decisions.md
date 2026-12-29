# The decisions

Twelve decisions for a project built with an AI assistant. Each has a reason, what happens without it, and three levels. **Practice is the baseline.** Lead is for where it matters most to the project. Learn is where everyone starts.

The decisions are about practices, not products. Tools are named only as examples, and any tool that does the same job is just as good. See [tools.md](tools.md) for the terms used here and common tools for each.

The person building the project is accountable for the baseline. The AI does much of the work, but it can't be responsible for it.

| | Decision | Skill |
| --- | --- | --- |
| BL-01 | All code lives in a hosted Git repository, every change is a change request, and a person merges it | `baseline-repo` |
| BL-02 | Code comes with unit tests, and every change request is tested before it can be merged | `baseline-testing` |
| BL-03 | Everything a build depends on is pinned to a version that can't move | `baseline-repo` |
| BL-04 | Dependencies are updated continuously, in small change requests | `baseline-repo` |
| BL-05 | What actually runs is scanned for known vulnerabilities, and dependency licenses are checked | `baseline-scanning` |
| BL-06 | The history and the version numbers say what changed | `baseline-repo` |
| BL-07 | Infrastructure and deployments are code, planned before they're applied | `baseline-iac` |
| BL-08 | Secrets stay out of the repo, the logs and the AI's context | `baseline-secrets` |
| BL-09 | What we create or change, we observe | `baseline-observability` |
| BL-10 | Anything not in Git is backed up, and the way back has been tried | `baseline-recovery` |
| BL-11 | When something breaks, the people affected hear about it and what was learned is written down | `baseline-recovery` |
| BL-12 | The practices and the reasons are written down where the AI reads them | `baseline-ai-instructions` |

## BL-01 Source code and review

All code and configuration lives in a Git repository on a code host, every change is a change request (a pull request or merge request), and a person reads and merges it.

**Why:** a change request puts the whole change in front of a person as a diff, with the reason for it and what the checks found. **Without it**, changes go straight to the server or to `main`, and the only record of what the AI did is a conversation that's gone tomorrow.

- **Learn:** the code is in a repo, but changes are pushed straight to `main` or made by hand on the server.
- **Practice:** every change is a change request that says why, the diff is read before merging, and the repo has a README and a license.
- **Lead:** branch protection on `main` only lets in squashed change requests with passing checks, the AI can open change requests but never merges them, every commit on `main` builds and passes its tests, and public repos have a security policy and a private way to report vulnerabilities.

## BL-02 Testing

Code comes with unit tests, every change request is built and tested in CI, and a failing check stops the merge.

**Why:** unit tests are the cheapest way to check code you didn't write yourself. They run in seconds and say exactly what broke, and a failing test tells the AI something is wrong before it tells you. **Without it**, the first test is production.

- **Learn:** few or no tests, and they run on a laptop when someone remembers.
- **Practice:** new and changed logic comes with unit tests in the same change request, CI builds and tests every change request, nothing untested or failing can be deployed, and the tests the AI writes are reviewed like the code.
- **Lead:** the checks are required to merge, every fixed bug gets a test so it can't come back, and there are integration tests for the parts that talk to something else.

## BL-03 Pinning

Every CI component, image and package a build or deploy depends on is pinned to an exact version that can't be moved.

**Why:** tags can be moved to different code by whoever controls them. In March 2025 the tags of the `tj-actions/changed-files` GitHub Action were moved to a malicious commit that printed workflow secrets into the logs (CVE-2025-30066), and the same thing can happen to any CI template, image or package referenced by a tag. **Without it**, a build can change underneath you without a commit in your repo.

- **Learn:** CI components on a tag or branch, images on `latest`.
- **Practice:** CI components pinned to a full commit SHA (with the version in a comment) or a digest, images as `name:version@sha256:...`, and lock files committed.
- **Lead:** what the project publishes comes with an SBOM and signed provenance.

## BL-04 Keeping up to date

Dependencies are updated continuously, in small change requests that a bot opens and a person merges.

**Why:** pins only stay safe if something moves them. **Without it**, updates happen once a year, all at once, when something is already broken.

- **Learn:** dependencies are updated when something breaks.
- **Practice:** an update bot opens change requests for security fixes and new versions in every ecosystem the repo uses, CI components and images included, and the release notes of major versions are read before merging.
- **Lead:** malicious package alerts are on where the platform has them, and update change requests don't sit long enough to pile up.

## BL-05 Vulnerability and license scanning

What actually runs is scanned for known vulnerabilities on a schedule, the critical ones that have a fix get fixed, and the licenses of dependencies are checked against what the project allows.

**Why:** the update bot sees the dependencies in manifests, not everything inside a container image or on a server, and nobody reads the license of every package an AI adds. **Without it**, the vulnerabilities are still there, you just don't know about them, and a dependency's license can quietly conflict with how the project is used or shared.

- **Learn:** the update bot's alerts are the only scanning, and nobody has looked at the licenses.
- **Practice:** a scheduled scan of the repo and of what is deployed, with an alert for critical vulnerabilities that can be fixed, and a CI check of new dependencies' licenses against a list of allowed licenses.
- **Lead:** an SBOM is made for everything that's built and scanned again every day, so new vulnerabilities are found without a rebuild, results are kept over time on a dashboard, and images pick up their base image's security fixes on every deploy.

## BL-06 History and versions

Commits follow Conventional Commits, and releases follow semantic versioning.

**Why:** a readable history is easy to come back to, and the version number tells users whether an update is safe. **Without it**, the history is a list of "fix" and "wip".

- **Learn:** commit messages are whatever was typed, and there are no tags.
- **Practice:** CI checks change request titles, change request descriptions say what changed and why, merges are squashed, releases are `vX.Y.Z` tags that never move, and there's a changelog.
- **Lead:** commit messages are also checked locally before the commit is made, releases are built by CI from a signed tag, and tags are protected from being moved or deleted.

## BL-07 Infrastructure and deployments as code

Servers, networks, DNS and the services on them are described in code, changed by change request, planned before they're applied, and deployed by automation, not by hand.

**Why:** nobody, human or AI, can review a click in a web console or a command typed on a server. **Without it**, the AI is changing things you can't see, and so are you, and only the person who did it last knows how to deploy.

- **Learn:** configuration and deploys are done by hand, maybe with notes, and deploying feels risky.
- **Practice:** the configuration is in the repo, the plan is posted on the change request, merging deploys it, rolling back is a revert and a merge, and deploys are recorded with what, where and when.
- **Lead:** a scheduled job checks for drift, the state is encrypted and backed up, anything that exists is imported before it's changed, the code is scanned for misconfigurations, and you know how often a deploy fails.

## BL-08 Secrets

Secrets never go in the repo, the logs or the AI's context, and every secret can be rotated.

**Why:** everything the AI reads, a config file, a log, the output of a command, ends up in the conversation, and maybe with the AI's provider. **Without it**, a secret leaks once and stays leaked.

- **Learn:** secrets in a `.env` file next to the code, hoping `.gitignore` is right.
- **Practice:** secrets in the CI platform's secret store, a secret manager or files outside the repo, secret scanning runs in CI on every change request and as push protection, its findings are dealt with straight away, and plans, logs and images are checked for secrets before they're shared.
- **Lead:** secrets are also caught before the commit is made, rotating a secret is a script or automatic, and static credentials are replaced with short-lived ones (workload identity federation, OIDC) where the platform allows it.

## BL-09 Observability

What we create or change, we observe. Everything that runs reports whether it's working and what it's doing, and someone is told when it isn't.

**Why:** when the tools do the heavy lifting, you run code you only partly understand. The diff says what it should do, the tests cover the cases someone thought of, and only the telemetry shows what it actually does. **Without it**, you find out it's broken when someone complains, and you never really understand what the AI built.

- **Learn:** you find out it's broken when someone tells you.
- **Practice:** metrics, logs or traces are collected, there's a dashboard, an alert fires when it's down, you notice a problem at about the same time as the people using it, and new or changed code comes with the telemetry that shows it working.
- **Lead:** you usually notice before the people using it, every change is checked in the telemetry after it's deployed, the deploys themselves are observed, alerts lead straight to the data that explains them, and they're based on what users experience (service level objectives).

## BL-10 Backups and recovery

Anything that isn't in Git is backed up somewhere else, and the way back has been tried.

**Why:** state, data and secrets aren't in the repo. **Without it**, one failed disk or deleted account is the difference between a bad evening and starting over.

- **Learn:** if the disk dies, start over.
- **Practice:** state, secrets and data are backed up off the device and away from the provider that runs them, the README has a written plan for rebuilding that covers data, infrastructure and credentials, and it's been tried at least once a year.
- **Lead:** rebuilding is mostly running the infrastructure code and restoring the backups, and the plan says what happens if it can't be restored in time.

## BL-11 Incidents and learning from failure

When something breaks, the people who depend on it hear about it, and what happened and what changed because of it is written down.

**Why:** the people using a project need to know when it's down, and the next AI session starts without any memory of this one. **Without it**, users find out on their own and the same thing breaks twice.

- **Learn:** it gets fixed and forgotten, and nobody knows who depends on it.
- **Practice:** you know who depends on the project and how to tell them when it's down, and after anything that hurt there's a blameless note on what happened, its cause and the actions, with a test or check so it doesn't happen again.
- **Lead:** write-ups are published for others to learn from, a post-mortem is closed only when its actions are done, and the lessons go into the AI's instructions.

## BL-12 Instructions for the AI

The practices, conventions and the reasons behind decisions are written down where the AI reads them, and the important ones are enforced by something other than the AI.

**Why:** the AI starts every session as a newcomer, and it follows instructions well but not every time. **Without it**, every session starts from zero, and the practices last as long as someone remembers to ask for them.

- **Learn:** the conventions are explained again in every session.
- **Practice:** each repo has instructions for the AI (`AGENTS.md` or the tool's own file) with its conventions, and decisions are written down with their reasons.
- **Lead:** the setup is reusable (skills, templates or a starter repo), and the rules that must not be broken are enforced by branch protection, CI and, where the tool has them, hooks.
