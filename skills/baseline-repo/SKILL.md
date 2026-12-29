---
name: baseline-repo
description: Create a repository, or bring an existing one up to the engineering baseline, on any code host (GitHub, GitLab, Bitbucket, Forgejo) - change requests and branch protection (BL-01), pinned CI components and images (BL-03), an update bot such as Dependabot or Renovate (BL-04), Conventional Commits, semantic versioning and a changelog (BL-06). Use when someone says "new repo", "start a project", "put this on GitHub or GitLab", "set up Dependabot or Renovate", "pin the actions", "add a commit check", "make a release", or asks to adopt the baseline.
---

# Repository baseline

Covers BL-01, BL-03, BL-04 and BL-06 from the `baseline` skill. Do all of it when the repo is created; it's cheaper than later. For an existing repo, do it as one change request titled `chore: adopt the engineering baseline`.

The steps are the same on every code host. The commands differ:

- GitHub: [references/github.md](references/github.md)
- GitLab: [references/gitlab.md](references/gitlab.md)
- Anything else: find the equivalent setting for each step in the host's documentation, and say which steps the host can't do. [../baseline/references/tools.md](../baseline/references/tools.md) lists the terms.

Ask before anything outward-facing: creating the repo, its visibility, pushing, and changing settings or branch protection. Never merge change requests yourself.

## 1. Create it (BL-01)

Create the repository on the code host (private unless the person says otherwise) and clone it.

If the person has more than one identity on code hosts (work and personal), the remote must exist **before** the first commit, and the identity should be chosen from it, for example with `includeIf "hasconfig:remote.*.url:..."` in `~/.gitconfig`. Check `git var GIT_AUTHOR_IDENT` before committing. History with the wrong email is expensive to fix.

Every repo gets a `README.md` (what it is, how to run it, how to deploy it) and a `LICENSE` (ask which; MIT is a common default). Public repos also get [templates/SECURITY.md](templates/SECURITY.md), [templates/CONTRIBUTING.md](templates/CONTRIBUTING.md) and the host's private vulnerability reporting, if it has one.

## 2. Change requests only (BL-01)

- Merges are squashed, with the change request's title as the commit title, so `main` reads as a list of Conventional Commits. Source branches are deleted after merging.
- Make one initial commit on `main` (a README and a license) and ask the person to push it. With the guard hook from `baseline-ai-instructions` installed, the AI can't.
- Then protect `main` (Lead): no direct pushes, no force pushes, merges only through change requests whose checks pass. Add the commit check now and the test jobs (BL-02) once they exist.

Some hosts enforce branch protection only on public repos or paid plans. If it isn't enforced, say so: the checks are still visible, and the person merging is the control.

## 3. Pin everything (BL-03)

- **CI components** (GitHub Actions, GitLab CI/CD components and `include:` templates, Bitbucket pipes): reference them by full commit SHA with the version in a comment, since tags and branches can be moved. Check that the SHA belongs to a release of the component's own repo.
- **Images:** `name:version@sha256:<digest>` in every Dockerfile `FROM`, Compose `image:` and CI `image:`. Never `latest` or a bare name; replace them with the version they point to today. Get the digest of the multi-arch index with `docker buildx imagetools inspect <image>:<version> --format '{{json .Manifest}}' | jq -r .digest`.
- **Packages:** commit the lock file (`go.sum`, `package-lock.json`, `uv.lock`, `poetry.lock`, `requirements.txt` with hashes, `.terraform.lock.hcl`).
- **CI permissions:** give each job only the permissions and tokens it needs, and don't let jobs that run code from change requests see deploy credentials.

## 4. Update bot (BL-04)

Turn on the host's security alerts, and set up a bot that opens change requests for new versions and security fixes:

- **Dependabot** on GitHub: [templates/dependabot.yml](templates/dependabot.yml) as `.github/dependabot.yml`.
- **Renovate** on any host (and on GitHub, if preferred): [templates/renovate.json](templates/renovate.json) in the repo root, with the Renovate app or a scheduled Renovate job.

Cover every ecosystem the repo actually has, CI components and images included. Both bots update a pinned SHA with its version comment, and an image tag with its digest. Configure them to use Conventional Commit prefixes (`ci(deps):`, `build(deps):`) so their change requests pass the commit check.

If the host can warn about malicious packages (Dependabot malware alerts on GitHub, for example), ask the person to turn it on when the repo has a package manifest.

When reviewing an update with a major version bump, read the release notes and say what breaks.

## 5. Commits and versions (BL-06)

Add a CI check of the change request title and every commit message:

- GitHub Actions: [templates/.github/workflows/commits.yml](templates/.github/workflows/commits.yml)
- GitLab CI: [templates/gitlab/commits.gitlab-ci.yml](templates/gitlab/commits.gitlab-ci.yml), included from `.gitlab-ci.yml`
- Elsewhere: the same script works in any CI that has the title and the base and head commits.

The CI check is what enforces the convention, whatever tool runs it. [commitlint](https://commitlint.js.org) with `@commitlint/config-conventional` is a common alternative to the script, especially in JavaScript projects.

Check locally too (Lead), so a bad message is caught before it's pushed: [templates/.pre-commit-config.yaml](templates/.pre-commit-config.yaml) runs [conventional-pre-commit](https://github.com/compilerla/conventional-pre-commit) on every commit message and TruffleHog on every commit (BL-08), with [pre-commit](https://pre-commit.com). Install it with `pre-commit install --hook-type pre-commit --hook-type commit-msg`. lefthook or husky with commitlint do the same. Local hooks can be skipped, so they never replace the CI check.

If the person keeps work and personal identities apart, set the CI variable `BLOCKED_EMAIL_PATTERN` (an extended regex such as `@example\.com$`) and the check fails on commits with those addresses.

Messages are `<type>(<scope>): <summary>` with a lower-case type and an imperative summary in plain English: `feat: add the export command`, `fix(api): retry on 503`, `ci(deps): bump the checkout action`. Types: feat, fix, docs, test, ci, build, refactor, perf, style, chore, revert. `!` after the type, or a `BREAKING CHANGE:` footer, marks a breaking change. Write this convention into the repo's AI instructions (`baseline-ai-instructions`).

Releases:

- Tags are `vMAJOR.MINOR.PATCH`, starting at `v0.1.0`. A published tag never moves.
- The commits since the last tag decide the bump: a breaking change gives a major (minor while on `0.x`), any `feat` a minor, otherwise a patch.
- `CHANGELOG.md` follows [Keep a Changelog](https://keepachangelog.com), starting from [templates/CHANGELOG.md](templates/CHANGELOG.md). Change requests add to `## [Unreleased]`.
- A release is a change request titled `chore: release vX.Y.Z` that only updates the changelog and version strings. After it's merged, the person tags the merge commit: `git tag -s vX.Y.Z -m vX.Y.Z && git push origin vX.Y.Z`.
- Lead: artifacts are built by CI when a `v*` tag is pushed, after checking the tag is on `main`, with an SBOM (Syft, BuildKit's `--sbom`, GoReleaser's `sboms`) and signed provenance (SLSA provenance, Sigstore cosign, GitHub artifact attestations). Protect `v*` tags so they can't be moved or deleted.

## Done means

- `main` takes changes only through change requests, and the person merges them.
- No CI component or image is referenced by a tag alone.
- The update bot covers every ecosystem in the repo.
- The commit check runs on every change request.
- There's a README, a license and a changelog.

Then suggest the next skills: `baseline-testing` and `baseline-ai-instructions`.
