# Engineering baseline

Claude Code skills for an engineering baseline: twelve decisions (BL-01 to BL-12) for projects built with GitHub and an AI assistant. The decisions are in `skills/baseline/references/decisions.md`; the README's table and each skill's levels must agree with it.

## Commands

- Check the skills: `python3 scripts/check-skills.py`
- Test the hook: `python3 skills/baseline-ai-instructions/hooks/test_guard_merge.py`
- Lint workflows: `actionlint .github/workflows/*.yml skills/*/templates/.github/workflows/*.yml`

## Conventions

- Every change is a pull request. Never merge, never push to `main`.
- Pull request titles and commits follow Conventional Commits.
- Skills are generic: no personal names, employers, internal systems, hosts or links. They must work for anyone.
- Every recommendation in a skill names its decision (BL-xx) and has a reason.
- The person is accountable: skills recommend and prepare, and leave merging, releasing and changing repository rules to the person.
- Actions in workflows and templates are pinned to a full commit SHA with the version in a comment.
- Add a line to `CHANGELOG.md` under `## [Unreleased]`.
