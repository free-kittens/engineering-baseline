#!/usr/bin/env python3
"""Claude Code PreToolUse hook for the engineering baseline (BL-01, BL-12).

The AI may open pull requests, but a person merges them. This hook blocks
Bash commands that would get around that:

- gh pr merge and glab mr merge, and merging through the GitHub or GitLab API
- git push to main or master, explicitly or from a checkout of them
- git push --force (use --force-with-lease on your own branch instead)
- deleting or moving remote tags (git push --delete, git push origin :refs/tags/...)

It reads the command as JSON on stdin ({"tool_name": "Bash", "tool_input":
{"command": ...}, "cwd": ...}) and exits with 2 to block it, as Claude Code's
PreToolUse hooks expect. Other assistants with pre-command hooks can call it
the same way. In Claude Code, add it to ~/.claude/settings.json or a
project's .claude/settings.json:

  "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [
    {"type": "command", "command": "python3 ~/.claude/hooks/guard-merge.py"}]}]}

On Windows it understands Git Bash paths (/c/dir) and names such as gh.exe.
Use the full path to python.exe in the command there.
"""
import json
import os
import re
import shlex
import subprocess
import sys

PROTECTED = {"main", "master"}


def current_branch(cwd):
    r = subprocess.run(["git", "-C", cwd, "rev-parse", "--abbrev-ref", "HEAD"],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def program(word):
    """Return a command's bare name: gh for gh.exe and /usr/bin/gh."""
    return re.split(r"[/\\]", word)[-1].lower().removesuffix(".exe")


def native_path(path, windows=os.name == "nt"):
    """Expand ~ and, on Windows, turn Git Bash's /c/dir into C:/dir."""
    path = os.path.expanduser(path)
    drive = re.match(r"/([A-Za-z])(?=/|$)", path) if windows else None
    return f"{drive[1].upper()}:{path[2:] or '/'}" if drive else path


def commands(command, base):
    """Yield (directory, words) for each simple command, following cd.

    The first word is reduced to the program's bare name.
    """
    cwd = base
    for part in re.split(r"&&|\|\||;|\||\n", command):
        try:
            words = shlex.split(part)
        except ValueError:
            continue
        if not words:
            continue
        if words[0] == "cd" and len(words) > 1:
            cwd = os.path.join(cwd, native_path(words[1]))
            continue
        yield cwd, [program(words[0])] + words[1:]


def check_git_push(cwd, args):
    """Return a reason to block, or None. args are the words after 'push'."""
    if any(a in ("--force", "-f") or (a.startswith("-") and not a.startswith("--") and "f" in a[1:])
           for a in args):
        return "git push --force is blocked. Use --force-with-lease on your own branch."
    if "--delete" in args or "-d" in args:
        return "Deleting remote branches or tags with git push is left to the person."
    positional = [a for a in args if not a.startswith("-")]
    refspecs = positional[1:]  # the first positional is the remote
    if not refspecs:
        branch = current_branch(cwd)
        if branch in PROTECTED:
            return f"Pushing {branch} directly is blocked. Push a branch and open a pull request."
        return None
    for spec in refspecs:
        if spec.startswith("+"):
            return "A forced refspec (+) is blocked. Use --force-with-lease on your own branch; published tags never move."
        if spec.startswith(":"):
            return "Deleting remote refs with git push is left to the person."
        dst = spec.split(":", 1)[1] if ":" in spec else spec
        name = dst.removeprefix("refs/heads/")
        if name in PROTECTED or (name == "HEAD" and current_branch(cwd) in PROTECTED):
            return f"Pushing to {name} is blocked. Push a branch and open a pull request."
    return None


def main():
    data = json.load(sys.stdin)
    if data.get("tool_name") != "Bash":
        return 0
    command = data.get("tool_input", {}).get("command", "")
    base = native_path(data.get("cwd") or os.getcwd())
    reasons = []
    for cwd, words in commands(command, base):
        if words[:3] in (["gh", "pr", "merge"], ["glab", "mr", "merge"]):
            reasons.append(f"{' '.join(words[:3])} is blocked: a person merges change requests.")
        elif words[0] in ("gh", "glab", "curl") and any(
                re.search(r"/pulls/\d+/merge\b|/merges\b|/merge_requests/\d+/merge\b", w) for w in words):
            reasons.append("Merging through the API is blocked: a person merges change requests.")
        elif words[0] == "git":
            i = 1
            while i < len(words) and words[i].startswith("-"):
                if words[i] in ("-C", "-c") and i + 1 < len(words):
                    if words[i] == "-C":
                        cwd = os.path.join(cwd, native_path(words[i + 1]))
                    i += 2
                else:
                    i += 1
            if i < len(words) and words[i] == "push":
                reason = check_git_push(cwd, words[i + 1:])
                if reason:
                    reasons.append(reason)
    if reasons:
        print("Baseline guard (BL-01):\n- " + "\n- ".join(reasons), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
