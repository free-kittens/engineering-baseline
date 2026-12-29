---
name: baseline-repo
description: Create a GitHub repository, or bring an existing one up to the engineering baseline - pull requests and rulesets (BL-01), pinned actions and images (BL-03), Dependabot (BL-04), Conventional Commits, semantic versioning and a changelog (BL-06). Use when someone says "new repo", "start a project", "put this on GitHub", "set up Dependabot", "pin the actions", "add a commit check", "make a release", or asks to adopt the baseline.
---

# Repository baseline

Covers BL-01, BL-03, BL-04 and BL-06 from the `baseline` skill. Do all of it when the repo is created; it's cheaper than later. For an existing repo, do it as one pull request titled `chore: adopt the engineering baseline`.

Ask before anything outward-facing: creating the repo, its visibility, pushing, and changing settings or rulesets. Never merge pull requests yourself.

## 1. Create it (BL-01)

```sh
R=<owner>/<name>
gh repo create $R --private --description "<one line>"   # --public only if the person says so
git clone git@github.com:$R.git && cd <name>
git var GIT_AUTHOR_IDENT   # check it's the identity the person wants in this repo
```

If the person has more than one GitHub identity (work and personal), the remote must exist **before** the first commit, and the identity should be chosen from it, for example with `includeIf "hasconfig:remote.*.url:..."` in `~/.gitconfig`. Check `git var GIT_AUTHOR_IDENT` before committing. History with the wrong email is expensive to fix.

Every repo gets a `README.md` (what it is, how to run it, how to deploy it) and a `LICENSE` (ask which; MIT is a common default). Public repos also get [templates/SECURITY.md](templates/SECURITY.md) and [templates/CONTRIBUTING.md](templates/CONTRIBUTING.md).

## 2. Pull requests only (BL-01)

Squash merges with the pull request title as the commit title, so `main` reads as a list of Conventional Commits:

```sh
gh api -X PATCH repos/$R \
  -F allow_squash_merge=true -F allow_merge_commit=false -F allow_rebase_merge=false \
  -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY \
  -F delete_branch_on_merge=true
```

Make one initial commit on `main` (a README and a license) and ask the person to push it; with the `guard-merge.py` hook from `baseline-ai-instructions` installed, the AI can't. Then add a ruleset (Lead): pull requests only, squash only, required checks. GitHub Free enforces rulesets on public repos only; on a private repo the checks are visible but not required.

```sh
gh api -X POST repos/$R/rulesets --input - <<'EOF'
{"name":"main","target":"branch","enforcement":"active","bypass_actors":[],
 "conditions":{"ref_name":{"include":["~DEFAULT_BRANCH"],"exclude":[]}},
 "rules":[{"type":"deletion"},{"type":"non_fast_forward"},
  {"type":"pull_request","parameters":{"allowed_merge_methods":["squash"],"required_approving_review_count":0,
   "dismiss_stale_reviews_on_push":false,"require_code_owner_review":false,"require_last_push_approval":false,
   "required_review_thread_resolution":false}},
  {"type":"required_status_checks","parameters":{"strict_required_status_checks_policy":false,
   "required_status_checks":[{"context":"check","integration_id":15368}]}}]}
EOF
```

Add the test job names (BL-02) to `required_status_checks` once they exist. `15368` is GitHub Actions.

Public repos: `gh api -X PUT repos/$R/private-vulnerability-reporting`.

## 3. Pin everything (BL-03)

- **Actions:** full commit SHA with the version in a comment. Never a tag or branch.

  ```yaml
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  ```

  Find the SHA of a tag with `gh api repos/<owner>/<action>/commits/<tag> --jq .sha`. Check that the tag is a release of the action's own repo.
- **Images:** `name:version@sha256:<digest>` in every Dockerfile `FROM` and Compose `image:`. Never `latest` or a bare name; replace them with the version they point to today. Get the digest of the multi-arch index with `docker buildx imagetools inspect <image>:<version> --format '{{json .Manifest}}' | jq -r .digest`.
- **Packages:** commit the lock file (`go.sum`, `package-lock.json`, `uv.lock`, `poetry.lock`, `requirements.txt` with hashes, `.terraform.lock.hcl`).
- **Workflows:** start every workflow with `permissions: {}` or `contents: read`, and give each job only what it needs. Use `persist-credentials: false` on checkout when the job doesn't push.

## 4. Dependabot (BL-04)

```sh
gh api -X PUT repos/$R/vulnerability-alerts
gh api -X PUT repos/$R/automated-security-fixes
```

Copy [templates/dependabot.yml](templates/dependabot.yml) to `.github/dependabot.yml`. Keep `github-actions`, keep one block per ecosystem the repo actually has and delete the rest. The commit message prefixes make Dependabot's pull requests pass the Conventional Commits check. Dependabot updates the SHA and its version comment together, and an image's tag and digest together.

If the repo has a package manifest (pip, Go, npm and others), ask the person to turn on **Dependabot malware alerts** in the repo's settings under Advanced Security. It has no API.

When reviewing a Dependabot pull request with a major version bump, read the release notes and say what breaks.

## 5. Commits and versions (BL-06)

Copy [templates/.github/workflows/commits.yml](templates/.github/workflows/commits.yml) to `.github/workflows/commits.yml`. It checks the pull request title and every commit message. If the person keeps work and personal identities apart, set a repository variable `BLOCKED_EMAIL_PATTERN` (an extended regex such as `@example\.com$`) and the check fails on commits with those addresses.

Messages are `<type>(<scope>): <summary>` with a lower-case type and an imperative summary in plain English: `feat: add the export command`, `fix(api): retry on 503`, `ci(deps): bump actions/checkout`. Types: feat, fix, docs, test, ci, build, refactor, perf, style, chore, revert. `!` after the type, or a `BREAKING CHANGE:` footer, marks a breaking change. Write this convention into the repo's AI instructions (`baseline-ai-instructions`).

Releases:

- Tags are `vMAJOR.MINOR.PATCH`, starting at `v0.1.0`. A published tag never moves.
- The commits since the last tag decide the bump: a breaking change gives a major (minor while on `0.x`), any `feat` a minor, otherwise a patch.
- `CHANGELOG.md` follows [Keep a Changelog](https://keepachangelog.com), starting from [templates/CHANGELOG.md](templates/CHANGELOG.md). Pull requests add to `## [Unreleased]`.
- A release is a pull request titled `chore: release vX.Y.Z` that only updates the changelog and version strings. After it's merged, the person tags the merge commit: `git tag -s vX.Y.Z -m vX.Y.Z && git push origin vX.Y.Z`.
- Lead: artifacts are built by a workflow on `push: tags: ["v*"]` that checks the tag is on `main`. Container images use `docker/build-push-action` with `sbom: true` and `actions/attest` for provenance; Go binaries use GoReleaser with `sboms`. Add a tag ruleset so tags can't be moved or deleted:

  ```sh
  gh api -X POST repos/$R/rulesets --input - <<'EOF'
  {"name":"release tags","target":"tag","enforcement":"active","bypass_actors":[],
   "conditions":{"ref_name":{"include":["refs/tags/v*"],"exclude":[]}},
   "rules":[{"type":"deletion"},{"type":"non_fast_forward"},{"type":"update"}]}
  EOF
  ```

## Done means

- `main` takes changes only through pull requests, and the person merges them.
- No action or image is referenced by a tag alone.
- Dependabot has a block for every ecosystem in the repo.
- The commits check runs on every pull request.
- There's a README, a license and a changelog.

Then suggest the next skills: `baseline-testing` and `baseline-ai-instructions`.
