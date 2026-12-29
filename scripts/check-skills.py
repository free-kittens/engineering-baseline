#!/usr/bin/env python3
"""Check the skills: front matter, names, descriptions and relative links.

Every skills/<name>/SKILL.md must start with YAML front matter that has a
`name` equal to the folder name and a `description` of at most 1024
characters, and every relative Markdown link in a skill must point to a file
that exists. Exits 1 and lists the problems if anything is wrong.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def front_matter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.strip()
    return fields


def main():
    problems = []
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not skills:
        problems.append("no skills found under skills/")
    for skill in skills:
        rel = skill.relative_to(ROOT)
        text = skill.read_text()
        fields = front_matter(text)
        if fields is None:
            problems.append(f"{rel}: no front matter")
            continue
        if fields.get("name") != skill.parent.name:
            problems.append(f"{rel}: name {fields.get('name')!r} doesn't match the folder {skill.parent.name!r}")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", fields.get("name", "")):
            problems.append(f"{rel}: name must be lower-case letters, digits and hyphens")
        description = fields.get("description", "")
        if not description:
            problems.append(f"{rel}: no description")
        elif len(description) > 1024:
            problems.append(f"{rel}: description is {len(description)} characters, the limit is 1024")
    for md in sorted(ROOT.glob("**/*.md")):
        if ".git" in md.parts:
            continue
        for target in LINK.findall(md.read_text()):
            if re.match(r"[a-z]+:", target) or target.startswith("/"):
                continue
            if not (md.parent / target).exists():
                problems.append(f"{md.relative_to(ROOT)}: broken link {target}")
    if problems:
        print("\n".join(problems))
        return 1
    print(f"{len(skills)} skills OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
