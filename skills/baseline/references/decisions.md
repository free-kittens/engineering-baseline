# The decisions

Twelve decisions for a project built with GitHub and an AI assistant. Each has a reason, what happens without it, and three levels. **Practice is the baseline.** Lead is for where it matters most to the project. Learn is where everyone starts.

The person building the project is accountable for the baseline. The AI does much of the work, but it can't be responsible for it.

| | Decision | Skill |
| --- | --- | --- |
| BL-01 | All code lives in GitHub, every change is a pull request, and a person merges it | `baseline-repo` |
| BL-02 | Code comes with unit tests, and every pull request is tested before it can be merged | `baseline-testing` |
| BL-03 | Everything a build depends on is pinned to a version that can't move | `baseline-repo` |
| BL-04 | Dependencies are updated continuously, in small pull requests | `baseline-repo` |
| BL-05 | What actually runs is scanned for known vulnerabilities | `baseline-scanning` |
| BL-06 | The history and the version numbers say what changed | `baseline-repo` |
| BL-07 | Infrastructure and deployments are code, planned before they're applied | `baseline-iac` |
| BL-08 | Secrets stay out of the repo, the logs and the AI's context | `baseline-secrets` |
| BL-09 | What we create or change, we observe | `baseline-observability` |
| BL-10 | Anything not in Git is backed up, and the way back has been tried | `baseline-recovery` |
| BL-11 | When something breaks, the people affected hear about it and what was learned is written down | `baseline-recovery` |
| BL-12 | The practices and the reasons are written down where the AI reads them | `baseline-ai-instructions` |

## BL-01 Source code and review

All code and configuration lives in a Git repository on GitHub, every change is a pull request, and a person reads and merges it.

**Why:** a pull request puts the whole change in front of a person as a diff, with the reason for it and what the checks found. **Without it**, changes go straight to the server or to `main`, and the only record of what the AI did is a conversation that's gone tomorrow.

- **Learn:** the code is in a repo, but changes are pushed straight to `main` or made by hand on the server.
- **Practice:** every change is a pull request that says why, the diff is read before merging, and the repo has a README and a license.
- **Lead:** a ruleset on `main` only lets in squashed pull requests with passing checks, the AI can open pull requests but never merges them, every commit on `main` builds and passes its tests, and public repos have a `SECURITY.md` and private vulnerability reporting.

## BL-02 Testing

Code comes with unit tests, every pull request is built and tested in CI, and a failing check stops the merge.

**Why:** unit tests are the cheapest way to check code you didn't write yourself. They run in seconds and say exactly what broke, and a failing test tells the AI something is wrong before it tells you. **Without it**, the first test is production.

- **Learn:** few or no tests, and they run on a laptop when someone remembers.
- **Practice:** new and changed logic comes with unit tests in the same pull request, a workflow builds and tests every pull request, nothing untested or failing can be deployed, and the tests the AI writes are reviewed like the code.
- **Lead:** the checks are required to merge, every fixed bug gets a test so it can't come back, and there are integration tests for the parts that talk to something else.

## BL-03 Pinning

Every action, image and package a build or deploy depends on is pinned to an exact version that can't be moved.

**Why:** tags can be moved to different code by whoever controls them. In March 2025 the tags of `tj-actions/changed-files` were moved to a malicious commit that printed workflow secrets into the logs (CVE-2025-30066). **Without it**, a build can change underneath you without a commit in your repo.

- **Learn:** actions on `@v4`, images on `latest`.
- **Practice:** actions on a full commit SHA with the version in a comment, images as `name:version@sha256:...`, and lock files committed.
- **Lead:** what the project publishes comes with an SBOM and signed provenance.

## BL-04 Keeping up to date

Dependencies are updated continuously, in small pull requests that a bot opens and a person merges.

**Why:** pins only stay safe if something moves them. **Without it**, updates happen once a year, all at once, when something is already broken.

- **Learn:** dependencies are updated when something breaks.
- **Practice:** Dependabot security and version updates for every ecosystem in the repo, GitHub Actions and Docker included, and the release notes of major versions are read before merging.
- **Lead:** malware alerts are on, and update pull requests don't sit long enough to pile up.

## BL-05 Vulnerability scanning

What actually runs is scanned for known vulnerabilities on a schedule, and the critical ones that have a fix get fixed.

**Why:** Dependabot sees the dependencies it knows about, not everything inside a container image. **Without it**, the vulnerabilities are still there, you just don't know about them.

- **Learn:** Dependabot alerts are the only scanning.
- **Practice:** a scheduled scan of the repo and the images that are deployed, with an alert for critical vulnerabilities that can be fixed.
- **Lead:** results are kept over time on a dashboard, and images pick up their base image's security fixes on every deploy.

## BL-06 History and versions

Commits follow Conventional Commits, and releases follow semantic versioning.

**Why:** a readable history is easy to come back to, and the version number tells users whether an update is safe. **Without it**, the history is a list of "fix" and "wip".

- **Learn:** commit messages are whatever was typed, and there are no tags.
- **Practice:** a workflow checks pull request titles, pull request descriptions say what changed and why, merges are squashed, releases are `vX.Y.Z` tags that never move, and there's a changelog.
- **Lead:** releases are built by a workflow from a signed tag, and a ruleset stops tags from being moved or deleted.

## BL-07 Infrastructure and deployments as code

Servers, networks, DNS and the services on them are described in code, changed by pull request, planned before they're applied, and deployed by automation, not by hand.

**Why:** nobody, human or AI, can review a click in a web interface or a command typed on a server. **Without it**, the AI is changing things you can't see, and so are you, and only the person who did it last knows how to deploy.

- **Learn:** configuration and deploys are done by hand, maybe with notes, and deploying feels risky.
- **Practice:** the configuration is in the repo, the plan is posted on the pull request, merging deploys it, rolling back is a revert and a merge, and deploys are recorded (for example with GitHub Environments).
- **Lead:** a scheduled job checks for drift, the state is encrypted and backed up, anything that exists is imported before it's changed, the code is scanned for misconfigurations, and you know how often a deploy fails.

## BL-08 Secrets

Secrets never go in the repo, the logs or the AI's context, and every secret can be rotated.

**Why:** everything the AI reads, a config file, a log, the output of a command, ends up in the conversation. **Without it**, a secret leaks once and stays leaked.

- **Learn:** secrets in a `.env` file next to the code, hoping `.gitignore` is right.
- **Practice:** secrets in Actions secrets or files outside the repo, GitHub secret scanning with push protection is on, findings are dealt with straight away, and plans, logs and images are checked for secrets before they're shared.
- **Lead:** rotating a secret is a script or automatic, and static credentials are replaced with short-lived ones (OIDC) where the platform allows it.

## BL-09 Observability

What we create or change, we observe. Everything that runs reports whether it's working and what it's doing, and someone is told when it isn't.

**Why:** when the tools do the heavy lifting, you run code you only partly understand. The diff says what it should do, the tests cover the cases someone thought of, and only the telemetry shows what it actually does. **Without it**, you find out it's broken when someone complains, and you never really understand what the AI built.

- **Learn:** you find out it's broken when someone tells you.
- **Practice:** metrics or logs are collected, there's a dashboard, an alert fires when it's down, you notice a problem at about the same time as the people using it, and new or changed code comes with the telemetry that shows it working.
- **Lead:** you usually notice before the people using it, every change is checked in the telemetry after it's deployed, the deploys themselves are observed, alerts lead straight to the data that explains them, and they're based on what users experience (service level objectives).

## BL-10 Backups and recovery

Anything that isn't in Git is backed up somewhere else, and the way back has been tried.

**Why:** state, data and secrets aren't in the repo. **Without it**, one failed disk is the difference between a bad evening and starting over.

- **Learn:** if the disk dies, start over.
- **Practice:** state, secrets and data are backed up off the device, the README has a written plan for rebuilding that covers data, infrastructure and credentials, and it's been tried at least once a year.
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
- **Practice:** each repo has instructions for the AI with its conventions, and decisions are written down with their reasons.
- **Lead:** the setup is a reusable skill, and the rules that must not be broken are enforced by hooks and CI.
