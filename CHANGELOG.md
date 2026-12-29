# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- The twelve baseline decisions, BL-01 to BL-12, with Learn, Practice and Lead levels.
- Skills: `baseline`, `baseline-repo`, `baseline-testing`, `baseline-scanning`, `baseline-iac`, `baseline-secrets`, `baseline-observability`, `baseline-recovery` and `baseline-ai-instructions`.
- Templates for Dependabot, the Conventional Commits check, test workflows for Go and Python, an osv-scanner workflow, `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `AGENTS.md` and a post-mortem.
- A guard hook that stops an AI assistant from merging change requests on GitHub or GitLab, pushing to `main` and force pushing, with unit tests.
- Tool-agnostic wording throughout, a list of terms and example tools (`tools.md`), GitHub and GitLab references for the repository setup, GitLab CI templates, and a Renovate configuration.
- `AGENTS.md` as the instructions template, read by many assistants.
