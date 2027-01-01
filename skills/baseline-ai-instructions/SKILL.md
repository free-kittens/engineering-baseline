---
name: baseline-ai-instructions
description: Instructions for the AI in the engineering baseline (BL-12) - write a repository's conventions, decisions and their reasons into AGENTS.md (or the assistant's own file, such as CLAUDE.md, copilot-instructions.md or GEMINI.md), keep lessons there, and enforce the rules that must not be broken with branch protection, CI and hooks as well. Use when setting up a new repo for AI-assisted work, when the AI keeps repeating a mistake, when a decision is made that the next session needs to know, or when asked to add a guardrail or hook.
---

# Instructions for the AI (BL-12)

**Decision:** the practices, conventions and the reasons behind decisions are written down where the AI reads them, and the important ones are enforced by something other than the AI.

The AI starts every session as a newcomer. It follows written instructions well, but not every time, so instructions carry the knowledge and checks carry the rules.

The person stays accountable for the baseline. Skills and instructions help them follow it; they don't take the responsibility over.

## The repo's instructions

Every repo has an `AGENTS.md` at the root, which many assistants read (Codex, Copilot, Cursor, Gemini CLI and others). If an assistant reads its own file instead, keep one source and point to it: Claude Code's `CLAUDE.md` can contain just `@AGENTS.md`, and other tools can be configured or given a one-line file that says to read `AGENTS.md`. Start from [templates/AGENTS.md](templates/AGENTS.md) and fill it in from the repo itself, then ask the person to check it. Keep it short: what someone would get wrong without it. The code already says the rest.

It contains:

- what the project is and how to build, test and run it, as exact commands;
- the conventions: commit messages, branches, where things live, code style that the linters don't enforce;
- the decisions, each with its reason, or links to them in `docs/decisions/`;
- what the AI must never do in this repo (merge, deploy, touch production data, print secrets);
- lessons from things that went wrong (BL-11), one line each.

## Decisions

When a decision is made that the next session needs to know, write it down where the AI will find it, with the reason and the date. A small decision is one line in `AGENTS.md`. A larger one gets a short record in `docs/decisions/NNNN-title.md`: context, decision, consequences, alternatives considered. Update or replace a decision when the context changes; don't let two contradict each other.

## Enforce what matters

For every rule where a mistake is expensive, add a check that doesn't depend on the AI remembering:

| Rule | Enforced by |
| --- | --- |
| A person merges change requests | Branch protection on `main` (`baseline-repo`), and a hook where the assistant supports one |
| Conventional Commits | The commit check in CI (`baseline-repo`) |
| Tests pass | Required checks (`baseline-testing`) |
| No secrets in the repo | Secret scanning with push protection (`baseline-secrets`) |
| The right git identity | A hook, or the commit check's `BLOCKED_EMAIL_PATTERN` |

The code host and CI are the controls that work whatever assistant is used, so they come first. Hooks add a second line on the person's own machine, and stop a mistake before it reaches the code host.

[hooks/guard-merge.py](hooks/guard-merge.py) blocks merging change requests (`gh pr merge`, `glab mr merge` and the GitHub and GitLab merge APIs), pushes to `main` or `master`, force pushes and deleting or moving remote refs. It reads a command as JSON on stdin and exits with 2 to block it, which is how Claude Code's `PreToolUse` hooks work. Assistants with a similar pre-command hook can call it the same way, perhaps with a small wrapper; for those without hooks, rely on branch protection and the assistant's own permission settings.

In Claude Code, copy it to `~/.claude/hooks/` and add it to `~/.claude/settings.json` (or the project's `.claude/settings.json`):

```json
{
  "hooks": {
    "PreToolUse": [
      {"matcher": "Bash", "hooks": [{"type": "command", "command": "python3 ~/.claude/hooks/guard-merge.py"}]}
    ]
  }
}
```

On Windows:

- Install Python, and use its full path with forward slashes in the command, for example `C:/Users/<user>/AppData/Local/Programs/Python/Python314/python.exe C:/Users/<user>/.claude/hooks/guard-merge.py`. Without that, `python3` can be a shortcut to the Microsoft Store, and a hook that fails to start blocks nothing.
- Install Git for Windows, which gives Claude Code its Bash tool, and add `"env": {"CLAUDE_CODE_USE_POWERSHELL_TOOL": "0"}` to the settings. The hook checks Bash commands only, so commands run through the PowerShell tool pass unchecked.

After installing it, on any system, ask the assistant to run `gh pr merge --help` and check that it's blocked.

With the hook installed, the person makes the first push to a new repo's `main` and merges every change request. That's the point.

Never weaken or remove a hook, branch protection or a required check to get a task done. Say what it blocked and let the person decide.

## Reusable skills

When the same setup is done in a second repo, write it down once so it can be reused: as a skill (the `SKILL.md` format is read by several assistants), a template repository, or a shared instructions file. These baseline skills are an example: they live in a repo of their own, with their own change requests, tests and changelog.

## Levels

- **Learn:** the conventions are explained again in every session.
- **Practice:** each repo has instructions for the AI with its conventions, and decisions are written down with their reasons.
- **Lead:** the setup is reusable (skills, templates or a starter repo), and the rules that must not be broken are enforced by branch protection, CI and, where the assistant has them, hooks.
