# Terms and tools

The baseline names practices, not products. These are the terms it uses and some tools that fill each role. They're examples, not recommendations, and the list isn't complete. Use what the project already has.

| Term | What it means | Examples |
| --- | --- | --- |
| AI assistant | The coding agent or chat assistant doing much of the work | Claude Code, ChatGPT and Codex, GitHub Copilot, Gemini CLI, Cursor |
| AI instructions | The file the assistant reads at the start of every session | `AGENTS.md` (read by many tools), `CLAUDE.md`, `.github/copilot-instructions.md`, `GEMINI.md`, `.cursor/rules` |
| Code host | Where the Git repository and its change requests live | GitHub, GitLab, Bitbucket, Codeberg and Forgejo, Azure DevOps |
| Change request | A proposed change shown as a diff, reviewed and merged | Pull request (GitHub, Bitbucket, Forgejo), merge request (GitLab) |
| Branch protection | Rules on the code host about what can reach `main` | GitHub rulesets, GitLab protected branches and push rules, Bitbucket branch restrictions |
| CI | Runs builds, tests and checks on every change request | GitHub Actions, GitLab CI/CD, Bitbucket Pipelines, Forgejo Actions, Woodpecker, Buildkite |
| CI component | Shared CI code pulled in by reference | GitHub Actions, GitLab CI/CD components and `include:` templates, Bitbucket pipes, container images used as steps |
| Update bot | Opens change requests for new versions and security fixes | Dependabot (GitHub), Renovate (any host), GitLab dependency scanning with Renovate |
| Vulnerability scanner | Finds known vulnerabilities in code, lock files, images and SBOMs | osv-scanner, Grype, Trivy, Snyk, GitLab dependency and container scanning, the code host's own alerts |
| SBOM | A list of everything in a build, with versions and licenses | Syft, Trivy, cdxgen, BuildKit's `--sbom`; in SPDX or CycloneDX format |
| License checker | Checks dependency licenses against an allow list | grant (reads SBOMs), Trivy, ScanCode, OSS Review Toolkit, go-licenses, pip-licenses, license-checker (npm), GitHub's dependency review, GitLab license approval policies, FOSSA |
| Secret scanning | Finds secrets in commits and blocks pushes that contain them | TruffleHog, gitleaks, GitHub secret scanning and push protection, GitLab secret detection and push protection |
| Local hooks | Checks run on the person's machine before a commit is made | pre-commit, lefthook, husky |
| Secret store | Where secrets live outside the repo | The CI platform's secrets or variables, a cloud secret manager (AWS, GCP, Azure), HashiCorp Vault, 1Password, sops with age |
| Infrastructure as code | Describes infrastructure so it can be planned and applied | OpenTofu, Terraform, Pulumi, AWS CloudFormation and CDK, Ansible, Docker Compose, Kubernetes manifests with Helm or Kustomize |
| Provider | Whoever runs the infrastructure | AWS, GCP, Azure, Hetzner, DigitalOcean, Njalla, a Raspberry Pi at home |
| Deploy record | A history of what was deployed where and when | GitHub Environments, GitLab environments and deployments, Argo CD, the deploy's own telemetry |
| Telemetry | Metrics, logs and traces from what runs | OpenTelemetry, Prometheus exporters, structured logs |
| Observability backend | Stores telemetry, shows dashboards and sends alerts | Grafana (Cloud or self-hosted), Honeycomb, Datadog, New Relic, Elastic, Google Cloud Observability, AWS CloudWatch |
| Commit convention | A format for commit messages | Conventional Commits |
| Commit linting | Checks commit messages against the convention | commitlint, conventional-pre-commit, commitizen, the baseline's own CI check |
| Related skills | Skills from others that go deeper on one subject | [OllyGarden's OpenTelemetry skills](https://github.com/ollygarden/opentelemetry-agent-skills); see [related-skills.md](related-skills.md) |
| Versioning | What version numbers mean | Semantic versioning |
