---
name: baseline-scanning
description: Vulnerability and license scanning for the engineering baseline (BL-05) - scan the repository and the container images that are actually deployed with a scanner such as osv-scanner, Grype or Trivy on a schedule, make SBOMs with Syft, check dependency licenses against an allow list, alert on fixable critical vulnerabilities, and patch them. Use when adding vulnerability or license scanning or SBOMs, when a scan or update bot alert reports a vulnerability, when asked "are we vulnerable to X" or "can we use this license", or when hardening a container image.
---

# Vulnerability and license scanning (BL-05)

**Decision:** what actually runs is scanned for known vulnerabilities on a schedule, the critical ones that have a fix get fixed, and the licenses of dependencies are checked against what the project allows.

An update bot only knows about the dependencies it can see in manifests. Most findings in a small project are in the container images it's built on, so scan what is deployed, not only the source.

## Set it up

Any scanner that reads lock files and container images will do: [osv-scanner](https://github.com/google/osv-scanner), [Trivy](https://trivy.dev), [Grype](https://github.com/anchore/grype), or the code host's own scanning (GitLab dependency and container scanning, GitHub code scanning). If the host already scans, use it and add only what it misses, usually the images that are deployed.

The templates run osv-scanner every morning against the repo's lock files and the images in `IMAGES`, pinned the way they run (`name:version@sha256:...`). They write a summary and fail when something is found, so the CI platform notifies the person:

- GitHub Actions: [templates/.github/workflows/osv-scan.yml](templates/.github/workflows/osv-scan.yml)
- GitLab CI: [templates/gitlab/osv-scan.gitlab-ci.yml](templates/gitlab/osv-scan.gitlab-ci.yml), run from a pipeline schedule

Before updating `OSV_VERSION`, take the new binary's SHA-256 from the release's checksums file: `gh release download -R google/osv-scanner <tag> -p '*SHA256SUMS*' -O -`.

Private images need a registry login in the job, with a token that can only read them.

## SBOMs (Lead)

An SBOM (software bill of materials) lists everything in a build, with versions and licenses. Make one for every image that's built, keep it, and scan the SBOM again every day: a vulnerability published tomorrow is found without rebuilding or pulling anything.

[templates/.github/workflows/sbom-scan.yml](templates/.github/workflows/sbom-scan.yml) does this with Anchore's tools: [Syft](https://github.com/anchore/syft) makes a CycloneDX SBOM of the repo and each image in `IMAGES`, [Grype](https://github.com/anchore/grype) scans each SBOM and fails on fixable criticals, [grant](https://github.com/anchore/grant) checks the licenses, and the SBOMs are kept as an artifact. The binaries are checked against the SHA-256 from each release's checksums file. Use it alongside osv-scanner or instead of it; running two scanners finds a bit more, at the price of triaging the same finding twice. On GitLab, run the same commands in a scheduled job. Trivy can do all three jobs on its own (`trivy image --format cyclonedx`, `trivy sbom`, `--scanners license`).

When the project publishes images or releases, attach the SBOM to them (`syft ... -o spdx-json`, or BuildKit's `--sbom=true`) so others can scan them too (BL-03 Lead).

## Licenses (Practice)

An AI adds dependencies without reading their licenses, and so do most people. Decide which licenses the project accepts, write them down, and let CI check them:

- Start from [templates/.grant.yaml](templates/.grant.yaml), an allow list of permissive licenses. A project that is never distributed can usually accept more, and one that is sold or shipped to customers may need less; that's the person's decision, not the AI's, so write the reason in `AGENTS.md`.
- Check every change request that adds a dependency: GitHub's [dependency-review-action](https://github.com/actions/dependency-review-action) with `allow-licenses`, GitLab's license approval policies, or grant or Trivy on the SBOM in any CI.
- Language tools work too: `go-licenses check`, `pip-licenses --allow-only`, `license-checker --onlyAllow` (npm), `cargo deny check licenses`.
- A dependency with no license, or an unknown one, is a question for the person, not something to ignore. Ignore a package only with a reason, in `ignore-packages`.

The license checks are about dependencies. The project's own license is chosen in `baseline-repo`.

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

- **Learn:** the update bot's alerts are the only scanning, and nobody has looked at the licenses.
- **Practice:** a scheduled scan of the repo and the deployed images, with an alert for critical vulnerabilities that can be fixed, and a CI check of dependency licenses against an allow list.
- **Lead:** an SBOM for everything that's built, scanned again every day; results kept over time on a dashboard (for example the counts sent as metrics), alerts only for fixable criticals, and images that pick up their base image's security fixes on every deploy.
