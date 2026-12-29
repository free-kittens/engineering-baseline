# The repository baseline on GitHub

Commands for each step of the `baseline-repo` skill with the GitHub CLI (`gh`). `R` is `<owner>/<name>`.

## 1. Create it

```sh
gh repo create $R --private --description "<one line>"   # --public only if the person says so
git clone git@github.com:$R.git
```

Public repos: `gh api -X PUT repos/$R/private-vulnerability-reporting`.

## 2. Change requests only

```sh
gh api -X PATCH repos/$R \
  -F allow_squash_merge=true -F allow_merge_commit=false -F allow_rebase_merge=false \
  -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY \
  -F delete_branch_on_merge=true
```

Branch protection is a ruleset. GitHub Free enforces rulesets on public repos only.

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

`check` is the job in the commits workflow; add the test job names later. `15368` is GitHub Actions.

## 3. Pin everything

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
```

The SHA of a tag: `gh api repos/<owner>/<action>/commits/<tag> --jq .sha`. Start every workflow with `permissions: {}` or `contents: read`, give each job only what it needs, and use `persist-credentials: false` on checkout when the job doesn't push.

## 4. Update bot

```sh
gh api -X PUT repos/$R/vulnerability-alerts
gh api -X PUT repos/$R/automated-security-fixes
```

Copy [../templates/dependabot.yml](../templates/dependabot.yml) to `.github/dependabot.yml` and keep a block per ecosystem the repo has. Dependabot malware alerts have no API: they're under Settings, Advanced Security.

## 5. Commits and versions

Copy [../templates/.github/workflows/commits.yml](../templates/.github/workflows/commits.yml) to `.github/workflows/commits.yml`. `BLOCKED_EMAIL_PATTERN` is a repository variable: `gh variable set BLOCKED_EMAIL_PATTERN`.

Release artifacts: a workflow on `push: tags: ["v*"]`, with `docker/build-push-action` and `sbom: true` plus `actions/attest` for images, or GoReleaser with `sboms` for binaries. Protect the tags:

```sh
gh api -X POST repos/$R/rulesets --input - <<'EOF'
{"name":"release tags","target":"tag","enforcement":"active","bypass_actors":[],
 "conditions":{"ref_name":{"include":["refs/tags/v*"],"exclude":[]}},
 "rules":[{"type":"deletion"},{"type":"non_fast_forward"},{"type":"update"}]}
EOF
```
