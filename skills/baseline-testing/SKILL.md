---
name: baseline-testing
description: Unit tests and CI checks for the engineering baseline (BL-02) - every change to logic comes with unit tests, and every change request is built and tested in CI (GitHub Actions, GitLab CI or any other) before it can be merged. Use when writing or changing code in a baseline repo, adding a CI pipeline, when a change request has no tests, when a check fails, or when someone asks "how should we test this".
---

# Testing (BL-02)

**Decision:** code comes with unit tests, every change request is built and tested in CI, and a failing check stops the merge.

Unit tests are the cheapest way to check code that a person didn't write themselves. When the AI writes the code, it has no excuse to skip them.

## When writing or changing code

- New or changed logic comes with unit tests **in the same change request**. Not "tests to follow".
- Test behavior, not implementation: inputs, outputs and the errors a caller can see. A test that mirrors the code line by line proves nothing.
- Cover the edge cases that matter: empty input, bad input, the boundary, the error path from a dependency.
- Mock only what crosses a boundary (network, clock, filesystem, other services). Prefer a small fake over a mocking framework.
- Fixing a bug: write the failing test first, then the fix, so the bug can't come back.
- Run the tests locally before pushing, and say in the change request description what was tested and what wasn't.
- Never weaken, skip or delete a failing test to make a check pass. Say it's failing and why, and let the person decide.

The person reviews the tests like the code. Help them: in the change request description, list the tests that were added and what each one proves.

## CI

Every repo has a CI pipeline that builds and tests on every change request and on `main`, with the same shape on any platform: pinned components and images, the least permissions the job needs, a timeout, and the project's own test command. Start from a template and adapt it:

- GitHub Actions: [Go](templates/.github/workflows/test-go.yml), [Python](templates/.github/workflows/test-python.yml)
- GitLab CI: [Go and Python](templates/gitlab/test.gitlab-ci.yml)
- Anything else: the same commands in the platform's pipeline format.

Add linting and type checks to the same pipeline when the language has them (`go vet`, `ruff`, `mypy`, `tsc`, `shellcheck`, `actionlint`).

Deploy jobs run only after the tests have passed (a dependency on the test job, or a later stage of the same pipeline), so nothing untested reaches production.

Once the pipeline has run once, make its jobs required for merging in the branch protection (see `baseline-repo`), so a failing check stops the merge.

## Levels

- **Learn:** few or no tests, run on a laptop when someone remembers.
- **Practice:** unit tests for new and changed logic in the same change request, CI that tests every change request, nothing untested or failing can be deployed, and tests reviewed like code.
- **Lead:** checks required to merge, a regression test for every fixed bug, and integration tests for the parts that talk to something else (a real database in a container, a recorded API response, a test server).
