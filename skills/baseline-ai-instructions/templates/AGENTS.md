# <Project name>

<One or two sentences: what this is, who uses it, where it runs.>

This project follows the engineering baseline (BL-01 to BL-12). The person who owns it is accountable for it; the AI helps.

This file is for every AI assistant used here. Tool-specific files (`CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`) only point to it.

## Commands

- Build: `<command>`
- Test: `<command>`
- Lint: `<command>`
- Run locally: `<command>`
- Deploy: merging to `main` runs `<pipeline or job>`. Never deploy by hand.

## Conventions

- Every change is a change request. Never merge, never push to `main`.
- Change request titles and commits follow Conventional Commits: `<type>(<scope>): <summary>`.
- New or changed logic comes with unit tests in the same change request.
- New or changed behavior comes with the telemetry that shows it working, and is checked after deploy.
- CI components are pinned to a commit SHA, images to a digest.
- Add a line to `CHANGELOG.md` under `## [Unreleased]` for anything a user would notice.

## Never

- Read, print or ask for secret values. Secrets are in `<where>`.
- Run `apply`, `destroy` or anything against production without being asked for that specific change.
- Skip, weaken or delete a failing test or a check to make it pass.

## Decisions

- YYYY-MM-DD: <decision>, because <reason>.

## Lessons

- YYYY-MM-DD: <what went wrong>, so <what to do instead>.
