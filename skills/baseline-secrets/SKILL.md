---
name: baseline-secrets
description: Secrets handling for the engineering baseline (BL-08) - keep passwords, tokens and keys out of the repo, the logs, plans and the AI's own context, and make every secret rotatable. Use whenever a task involves a password, token, API key, certificate, .env file or credential, when setting up CI secrets, when a secret may have leaked, or when writing a script that reads one.
---

# Secrets (BL-08)

**Decision:** secrets never go in the repo, the logs or the AI's context, and every secret can be rotated.

Everything the AI reads, a file, a log, the output of a command, becomes part of the conversation. Treat that as a place secrets must not go.

## Rules for the AI

- **Don't read secret values.** Don't `cat` a `.env`, a token file, a kubeconfig or a state file. Check that a secret exists or works without printing it: `test -s file`, `wc -c`, a request that only prints the HTTP status.
- **Don't put secrets on a command line** or in a URL. They end up in shell history, process lists and logs. Pass them through files, stdin or environment variables set by the tool that owns them.
- **Don't ask the person to paste a secret into the chat.** Tell them where to put it (`gh secret set NAME`, which prompts; a file with `chmod 600`; their password manager) and continue once they say it's done.
- **Scripts that handle secrets never echo them,** use `set +x` around them, and fail without printing the value.
- If a secret is printed by accident, say so straight away and recommend rotating it. Don't wait to be asked.

## Where secrets live

| Where | How |
| --- | --- |
| CI | The platform's secrets or protected variables (GitHub Actions secrets, GitLab protected and masked variables), scoped to the jobs and branches that need them. Use OIDC or workload identity federation to the cloud provider instead of long-lived keys where it's supported (Lead). |
| An application in the cloud | The provider's secret manager (AWS Secrets Manager, GCP Secret Manager, Azure Key Vault) or Vault, read at runtime. |
| A server or a Raspberry Pi | A file outside the repo, owned by the service's user, mode `600`, referenced by path from Compose (`secrets:` or `env_file:`). |
| A laptop | The password manager or the OS keychain, not a dotfile in the repo. |
| Infrastructure state | Encrypted state (see `baseline-iac`). |

The repo has a `.gitignore` for `.env`, `*.tfstate*`, keys and credential files before the first secret exists, and an `.env.example` with names but no values.

## Leaks in plans and logs

- Mark variables and outputs as sensitive (`sensitive = true`), and check what a provider treats as sensitive before a plan is posted on a change request.
- Mask values the pipeline derives at runtime (`::add-mask::` in GitHub Actions; masked variables in GitLab).
- Check container images for files that shouldn't be there (`.env`, keys, `.git`) with a `.dockerignore` and, where available, a scanner such as `trivy image --scanners secret`.
- Turn on secret scanning with push protection (Practice), and deal with a finding straight away: rotate first, then clean up. On GitHub: `gh api -X PATCH repos/<owner>/<repo> --input -` with `{"security_and_analysis":{"secret_scanning":{"status":"enabled"},"secret_scanning_push_protection":{"status":"enabled"}}}`. On GitLab: secret push protection and the Secret Detection CI template. Anywhere: gitleaks or TruffleHog in CI and as a pre-commit hook.

## Rotation

Every secret has a known way to replace it. At Lead it's a script that takes the new value without echoing it, tests it, installs it and puts the old one back if the test fails. The old secret is revoked only after the new one works.

If a secret has been committed, it is leaked, even if the commit is removed. Rotate it first, then clean up the history if the person wants to.

## Levels

- **Learn:** secrets in a `.env` next to the code, hoping `.gitignore` is right.
- **Practice:** secrets in the CI platform's secret store, a secret manager or files outside the repo, secret scanning with push protection on and its findings dealt with straight away, and plans, logs and images checked for secrets before they're shared.
- **Lead:** rotation is a script or automatic, and static credentials are replaced with short-lived ones (OIDC, workload identity federation) where the platform allows it.
