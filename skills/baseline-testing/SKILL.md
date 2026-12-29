---
name: baseline-testing
description: Unit tests and CI checks for the engineering baseline (BL-02) - every change to logic comes with unit tests, and every pull request is built and tested in GitHub Actions before it can be merged. Use when writing or changing code in a baseline repo, adding a CI workflow, when a pull request has no tests, when a check fails, or when someone asks "how should we test this".
---

# Testing (BL-02)

**Decision:** code comes with unit tests, every pull request is built and tested in CI, and a failing check stops the merge.

Unit tests are the cheapest way to check code that a person didn't write themselves. When the AI writes the code, it has no excuse to skip them.

## When writing or changing code

- New or changed logic comes with unit tests **in the same pull request**. Not "tests to follow".
- Test behavior, not implementation: inputs, outputs and the errors a caller can see. A test that mirrors the code line by line proves nothing.
- Cover the edge cases that matter: empty input, bad input, the boundary, the error path from a dependency.
- Mock only what crosses a boundary (network, clock, filesystem, other services). Prefer a small fake over a mocking framework.
- Fixing a bug: write the failing test first, then the fix, so the bug can't come back.
- Run the tests locally before pushing, and say in the pull request description what was tested and what wasn't.
- Never weaken, skip or delete a failing test to make a check pass. Say it's failing and why, and let the person decide.

The person reviews the tests like the code. Help them: in the pull request description, list the tests that were added and what each one proves.

## CI

Every repo has a workflow that builds and tests on every pull request and on `main`. Start from a template and adapt it:

- Go: [templates/.github/workflows/test-go.yml](templates/.github/workflows/test-go.yml)
- Python: [templates/.github/workflows/test-python.yml](templates/.github/workflows/test-python.yml)
- Anything else: the same shape. Pinned actions, `permissions: contents: read`, a timeout, and the project's own test command.

Add linting and type checks to the same workflow when the language has them (`go vet`, `ruff`, `mypy`, `tsc`, `shellcheck`, `actionlint`).

Deploy workflows run only after the tests have passed (`needs:` the test job, or triggered by a successful run on `main`), so nothing untested reaches production.

Once the workflow has run once, add its job names to the required status checks of the `main` ruleset (see `baseline-repo`), so a failing check stops the merge.

## Levels

- **Learn:** few or no tests, run on a laptop when someone remembers.
- **Practice:** unit tests for new and changed logic in the same pull request, a workflow that tests every pull request, nothing untested or failing can be deployed, and tests reviewed like code.
- **Lead:** checks required to merge, a regression test for every fixed bug, and integration tests for the parts that talk to something else (a real database in a container, a recorded API response, a test server).
