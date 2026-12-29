---
name: baseline-scanning
description: Vulnerability scanning for the engineering baseline (BL-05) - scan the repository and the container images that are actually deployed with a scanner such as osv-scanner, Trivy or Grype on a schedule, alert on fixable critical vulnerabilities, and patch them. Use when adding vulnerability scanning, when a scan or Dependabot alert reports a vulnerability, when asked "are we vulnerable to X", or when hardening a container image.
---

# Vulnerability scanning (BL-05)

**Decision:** what actually runs is scanned for known vulnerabilities on a schedule, and the critical ones that have a fix get fixed.

An update bot only knows about the dependencies it can see in manifests. Most findings in a small project are in the container images it's built on, so scan what is deployed, not only the source.

## Set it up

Any scanner that reads lock files and container images will do: [osv-scanner](https://github.com/google/osv-scanner), [Trivy](https://trivy.dev), [Grype](https://github.com/anchore/grype), or the code host's own scanning (GitLab dependency and container scanning, GitHub code scanning). If the host already scans, use it and add only what it misses, usually the images that are deployed.

The templates run osv-scanner every morning against the repo's lock files and the images in `IMAGES`, pinned the way they run (`name:version@sha256:...`). They write a summary and fail when something is found, so the CI platform notifies the person:

- GitHub Actions: [templates/.github/workflows/osv-scan.yml](templates/.github/workflows/osv-scan.yml)
- GitLab CI: [templates/gitlab/osv-scan.gitlab-ci.yml](templates/gitlab/osv-scan.gitlab-ci.yml), run from a pipeline schedule

Before updating `OSV_VERSION`, take the new binary's SHA-256 from the release's checksums file: `gh release download -R google/osv-scanner <tag> -p '*SHA256SUMS*' -O -`.

Private images need a registry login in the job, with a token that can only read them.

## Triage a finding

1. Is the vulnerable code in what runs? A library in a build stage that isn't in the final image doesn't count. For Go, `govulncheck` tells whether the vulnerable function is actually called.
2. Is there a fix? Check the fixed version for the image's own OS release. A fix only in the next Debian release isn't available to this image.
3. Fix it in the smallest way:
   - a dependency: bump it, or let the update bot's change request through;
   - a base image: bump to a patched tag, or add `RUN apk upgrade --no-cache` (Alpine) or `apt-get upgrade` after the pinned `FROM` so every build picks up the distribution's fixes;
   - a bloated image: use a multi-stage build so build tools (git, compilers, curl) aren't in the final image.
4. If it can't be fixed or doesn't apply, ignore it with a reason and an expiry date in `osv-scanner.toml`, never silently:

   ```toml
   [[IgnoredVulns]]
   id = "GO-2026-0000"
   ignoreUntil = 2027-03-31
   reason = "Vulnerable function is never called (govulncheck), waiting for upstream release"
   ```

Report what was found, what was fixed and what is left, with the reason for each one left.

## Levels

- **Learn:** the update bot's alerts are the only scanning.
- **Practice:** a scheduled scan of the repo and the deployed images, with an alert for critical vulnerabilities that can be fixed.
- **Lead:** results kept over time on a dashboard (for example the counts sent as metrics), alerts only for fixable criticals, and images that pick up their base image's security fixes on every deploy.
