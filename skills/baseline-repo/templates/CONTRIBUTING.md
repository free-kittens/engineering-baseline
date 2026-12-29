# Contributing

Thanks for wanting to help. Issues and pull requests are welcome.

- Every change is a pull request (or merge request) to `main`, squash-merged by a maintainer once the checks pass.
- Titles and commit messages follow [Conventional Commits](https://www.conventionalcommits.org): `<type>(<scope>): <summary>`, for example `feat: add the export command` or `fix(api): retry on 503`. Types: feat, fix, docs, test, ci, build, refactor, perf, style, chore, revert. Add `!` after the type for a breaking change.
- New or changed logic comes with unit tests.
- Add a line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
- CI components are pinned to a full commit SHA and images to a digest. An update bot keeps them up to date.
- Never commit secrets. Report security problems as described in `SECURITY.md`.

Changes made with AI assistants are welcome, and the person opening the pull request is responsible for them like any other change.
