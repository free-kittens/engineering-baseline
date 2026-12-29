# Engineering baseline

Skills for an engineering baseline: twelve decisions (BL-01 to BL-12) for projects built with an AI assistant, on any code host, CI, cloud or observability backend. The decisions are in `skills/baseline/references/decisions.md`; the README's table and each skill's levels must agree with it.

## Commands

- Check the skills: `python3 scripts/check-skills.py`
- Test the hook: `python3 skills/baseline-ai-instructions/hooks/test_guard_merge.py`
- Lint workflows: `actionlint .github/workflows/*.yml skills/*/templates/.github/workflows/*.yml`
- Lint YAML: `yamllint -d relaxed .github skills`
- README banner and badges: edit and run `python3 scripts/banner.py`; it rewrites the generated block in the README. When a decision is renamed, update `DECISIONS` there too.

## Conventions

- Every change is a pull request. Never merge, never push to `main`.
- Pull request titles and commits follow Conventional Commits.
- Skills are generic: no personal names, employers, internal systems, hosts or links. They must work for anyone.
- Write plain statements. No negative parallelism ("practices, not products", "X isn't Y, it's Z", "rather than" contrasts): say what something is or does, and give the reason when a rule needs one.
- Skills are tool-agnostic: decisions name practices. Products appear only as examples, with alternatives, and platform-specific commands go in a skill's `references/` or `templates/` (GitHub and GitLab at least). `skills/baseline/references/tools.md` lists the terms.
- Every recommendation in a skill names its decision (BL-xx) and has a reason.
- The person is accountable: skills recommend and prepare, and leave merging, releasing and changing repository rules to the person.
- Actions in workflows and templates are pinned to a full commit SHA with the version in a comment.
- Add a line to `CHANGELOG.md` under `## [Unreleased]`.
