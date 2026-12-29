# The repository baseline on GitLab

Settings for each step of the `baseline-repo` skill on GitLab, with the GitLab CLI (`glab`) where it helps. `P` is the URL-encoded project path (`group%2Fname`). Some features depend on the GitLab tier; check the current documentation, and say which steps the person's tier can't do.

## 1. Create it

```sh
glab repo create <group>/<name> --private --description "<one line>"   # --public only if the person says so
git clone git@gitlab.com:<group>/<name>.git
```

## 2. Change requests only

Merge requests are squashed, need a passing pipeline, and delete the source branch:

```sh
glab api -X PUT projects/$P \
  -f squash_option=always \
  -f only_allow_merge_if_pipeline_succeeds=true \
  -f remove_source_branch_after_merge=true
```

Set the squash commit template to `%{title}` in Settings, Merge requests, so the merge request title becomes the commit on `main`.

Protect `main` so nobody pushes to it directly and merges are done by maintainers:

```sh
glab api -X DELETE projects/$P/protected_branches/main   # if it's already protected with other settings
glab api -X POST projects/$P/protected_branches -f name=main -f push_access_level=0 -f merge_access_level=40 -f allow_force_push=false
```

## 3. Pin everything

Pin CI/CD components and remote includes to a commit SHA, with the version in a comment:

```yaml
include:
  - component: $CI_SERVER_FQDN/<group>/<project>/<component>@<full-commit-sha> # v1.2.3
```

Pin every job `image:` by digest. Keep deploy credentials in protected variables, which only pipelines on protected branches and tags can read.

## 4. Update bot

Use [Renovate](https://docs.renovatebot.com) with [../templates/renovate.json](../templates/renovate.json), either as a scheduled pipeline in a separate project or through a hosted Renovate service. GitLab's own dependency and container scanning can report vulnerabilities, but they don't open merge requests for updates.

## 5. Commits and versions

Copy [../templates/gitlab/commits.gitlab-ci.yml](../templates/gitlab/commits.gitlab-ci.yml) into the repo and include it from `.gitlab-ci.yml`:

```yaml
include:
  - local: ci/commits.gitlab-ci.yml
```

`BLOCKED_EMAIL_PATTERN` is a CI/CD variable in the project's settings.

Protect `v*` tags so only maintainers can create them and nobody can move or delete them:

```sh
glab api -X POST projects/$P/protected_tags -f 'name=v*' -f create_access_level=40
```

Release artifacts: a pipeline job with `rules: - if: $CI_COMMIT_TAG`, building with an SBOM (Syft, or BuildKit's `--sbom`) and signing with cosign.
