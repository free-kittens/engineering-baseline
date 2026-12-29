---
name: baseline-ai-instructions
description: Instructions for the AI in the engineering baseline (BL-12) - write a repository's conventions, decisions and their reasons into CLAUDE.md or AGENTS.md, keep lessons there, and enforce the rules that must not be broken with hooks and CI instead of trusting instructions alone. Use when setting up a new repo for AI-assisted work, when the AI keeps repeating a mistake, when a decision is made that the next session needs to know, or when asked to add a guardrail or hook.
---

# Instructions for the AI (BL-12)

**Decision:** the practices, conventions and the reasons behind decisions are written down where the AI reads them, and the important ones are enforced by something other than the AI.

The AI starts every session as a newcomer. It follows written instructions well, but not every time, so instructions carry the knowledge and checks carry the rules.

The person stays accountable for the baseline. Skills and instructions help them follow it; they don't take the responsibility over.

## The repo's instructions

Every repo has a `CLAUDE.md` (or `AGENTS.md`, if other tools are used too) at the root. Start from [templates/CLAUDE.md](templates/CLAUDE.md) and fill it in from the repo itself, then ask the person to check it. Keep it short: what someone would get wrong without it, not what the code already says.

It contains:

- what the project is and how to build, test and run it, as exact commands;
- the conventions: commit messages, branches, where things live, code style that the linters don't enforce;
- the decisions, each with its reason, or links to them in `docs/decisions/`;
- what the AI must never do in this repo (merge, deploy, touch production data, print secrets);
- lessons from things that went wrong (BL-11), one line each.

## Decisions

When a decision is made that the next session needs to know, write it down where the AI will find it, with the reason and the date. A small decision is one line in `CLAUDE.md`. A larger one gets a short record in `docs/decisions/NNNN-title.md`: context, decision, consequences, alternatives considered. Update or replace a decision when the context changes; don't let two contradict each other.

## Enforce what matters

For every rule where a mistake is expensive, add a check that doesn't depend on the AI remembering:

| Rule | Enforced by |
| --- | --- |
| A person merges pull requests | Ruleset on `main` (`baseline-repo`) and [hooks/guard-merge.py](hooks/guard-merge.py) |
| Conventional Commits | The commits workflow (`baseline-repo`) |
| Tests pass | Required status checks (`baseline-testing`) |
| No secrets in the repo | Secret scanning with push protection (`baseline-secrets`) |
| The right git identity | A hook or the commits workflow's `BLOCKED_EMAIL_PATTERN` |

`hooks/guard-merge.py` is a Claude Code `PreToolUse` hook that blocks `gh pr merge`, pushes to `main` or `master`, force pushes and deleting or moving remote refs. Install it by copying it to `~/.claude/hooks/` and adding it to `~/.claude/settings.json` (or the project's `.claude/settings.json`):

```json
{
  "hooks": {
    "PreToolUse": [
      {"matcher": "Bash", "hooks": [{"type": "command", "command": "python3 ~/.claude/hooks/guard-merge.py"}]}
    ]
  }
}
```

With the hook installed, the person makes the first push to a new repo's `main` and merges every pull request. That's the point.

Never weaken or remove a hook, a ruleset or a required check to get a task done. Say what it blocked and let the person decide.

## Reusable skills

When the same setup is done in a second repo, write it down as a skill instead of explaining it again. These baseline skills are an example: they live in a repo of their own, with their own pull requests, tests and changelog.

## Levels

- **Learn:** the conventions are explained again in every session.
- **Practice:** each repo has instructions for the AI with its conventions, and decisions are written down with their reasons.
- **Lead:** the setup is a reusable skill, and the rules that must not be broken are enforced by hooks and CI.
