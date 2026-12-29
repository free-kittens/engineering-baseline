# Builds the ANSI .nfo banner and the badges at the top of README.md, in the style of the
# free-kittens profile. GitHub shows it in colour inside an ```ansi code block.
# Run: python3 scripts/banner.py         (rewrites the banner in README.md)
#      python3 scripts/banner.py --check (fails if README.md is out of date)
import itertools
import os
import sys

GLYPHS = {
    'B': ["##### ", "##  ##", "##### ", "##  ##", "##  ##", "##### "],
    'A': [" #### ", "##  ##", "##  ##", "######", "##  ##", "##  ##"],
    'S': [" #####", "##    ", " #### ", "    ##", "    ##", "##### "],
    'E': ["######", "##    ", "##### ", "##    ", "##    ", "######"],
    'L': ["##    ", "##    ", "##    ", "##    ", "##    ", "######"],
    'I': ["####", " ## ", " ## ", " ## ", " ## ", "####"],
    'N': ["##  ##", "### ##", "######", "## ###", "##  ##", "##  ##"],
}
WORD = "BASELINE"
BOUNCE = [0, 1, 0, 1, 0, 1, 0, 1]
DRIPS = {1: [(0, 3)], 4: [(1, 2)], 7: [(4, 4)]}  # letter index -> [(col in glyph, length)]
H = 6
W = 96

DECISIONS = [
    ("BL-01", "source code and review", "baseline-repo"),
    ("BL-02", "testing", "baseline-testing"),
    ("BL-03", "pinning", "baseline-repo"),
    ("BL-04", "keeping up to date", "baseline-repo"),
    ("BL-05", "vulnerability and license scanning", "baseline-scanning"),
    ("BL-06", "history and versions", "baseline-repo"),
    ("BL-07", "infrastructure and deployments as code", "baseline-iac"),
    ("BL-08", "secrets", "baseline-secrets"),
    ("BL-09", "observability", "baseline-observability"),
    ("BL-10", "backups and recovery", "baseline-recovery"),
    ("BL-11", "incidents and learning from failure", "baseline-recovery"),
    ("BL-12", "instructions for the ai", "baseline-ai-instructions"),
]

REPO = "free-kittens/engineering-baseline"
BADGES = [
    f"[![validate](https://img.shields.io/github/actions/workflow/status/{REPO}/validate.yml?branch=main&label=validate&style=flat-square&color=b048b5)](https://github.com/{REPO}/actions/workflows/validate.yml)",
    f"[![commits](https://img.shields.io/github/actions/workflow/status/{REPO}/commits.yml?label=commits&style=flat-square&color=b048b5)](https://github.com/{REPO}/actions/workflows/commits.yml)",
    f"[![release](https://img.shields.io/github/v/release/{REPO}?display_name=tag&sort=semver&style=flat-square&color=b048b5)](https://github.com/{REPO}/releases)",
    f"[![license](https://img.shields.io/github/license/{REPO}?style=flat-square&color=3b4cc0)](LICENSE)",
    "[![agent skills](https://img.shields.io/badge/agent%20skills-12%20decisions-3b4cc0?style=flat-square)](https://agentskills.io)",
    "[![conventional commits](https://img.shields.io/badge/conventional%20commits-1.0.0-3b4cc0?style=flat-square)](https://www.conventionalcommits.org)",
]

ESC = "\x1b["


def c(code, s):
    return f"{ESC}{code}m{s}{ESC}0m"


def tag():
    """Graffiti tag: bouncing letters, italic slant, drop shadow, paint drips."""
    grid, drips, x = set(), [], 0
    for i, ch in enumerate(WORD):
        g, b = GLYPHS[ch], BOUNCE[i]
        for r, line in enumerate(g):
            for cx, p in enumerate(line):
                if p == "#":
                    grid.add((r + b, x + cx))
        for dc, ln in DRIPS.get(i, []):
            drips.append((H + b, x + dc, ln))
        x += len(g[0]) + 2
    slant = lambda r: H + 1 - r
    mask = {(r, col + slant(r)) for r, col in grid}
    drip = {}
    for r0, col, ln in drips:
        for k in range(ln):
            drip[(r0 + k, col + slant(r0 - 1))] = "▌" if k < ln - 1 else "▘"
    shadow = {(r + 1, col + 1) for r, col in mask} - mask
    cells = mask | shadow | set(drip)
    width = max(col for _, col in cells) + 1
    height = max(r for r, _ in cells) + 1
    shades = ["1;37", "1;37", "1;35", "1;35", "0;35", "0;35", "0;35"]
    lines = []
    for r in range(height):
        row = []
        for col in range(width):
            if (r, col) in mask:
                row.append((shades[min(r, len(shades) - 1)], "█"))
            elif (r, col) in drip:
                row.append(("1;35", drip[(r, col)]))
            elif (r, col) in shadow:
                row.append(("0;34", "▒"))
            else:
                row.append((None, " "))
        out = ""
        for k, grp in itertools.groupby(row, key=lambda t: t[0]):
            txt = "".join(t[1] for t in grp)
            out += txt if k is None else c(k, txt)
        lines.append((" " * ((W - width) // 2) + out).rstrip())
    return lines


def center(s, visible):
    return " " * ((W - visible) // 2) + s


def section(name):
    return c("0;34", "══") + c("0;35", "[ ") + c("1;35", name) + c("0;35", " ]") + c("0;34", "═" * (W - 6 - len(name)))


def field(k, v, col="1;37"):
    return c("2;37", f"{k:<8}:") + " " + c(col, v)


def row(k1, v1, k2, v2, col2="1;37"):
    return "  " + field(k1, v1) + " " * (38 - 10 - len(v1)) + field(k2, v2, col2)


def banner():
    bar = "█" * 34
    top = (c("0;35", "╲  ╲  ") + c("0;34", "────════") + c("0;35", "░▒▓") + c("0;34", bar)
           + c("0;35", "▓▒░") + c("0;34", "════────") + c("0;35", "  ╱  ╱"))
    top_vis = 6 + 8 + 3 + len(bar) + 3 + 8 + 6
    sub = "e n g i n e e r i n g"
    mid1 = c("0;34", "╲ ╲") + " " * 6 + c("0;35", "╲") + "   " + c("1;37", sub) + "   " + c("0;35", "╱") + " " * 6 + c("0;34", "╱ ╱")
    mid_vis = 3 + 6 + 1 + 3 + len(sub) + 3 + 1 + 6 + 3
    mid2 = c("0;34", "╱ ╱") + " " * 6 + c("0;35", "╱") + " " * (3 + (len(sub) - 5) // 2) + c("1;35", "=^.^=") + " " * (3 + len(sub) - 5 - (len(sub) - 5) // 2) + c("0;35", "╲") + " " * 6 + c("0;34", "╲ ╲")
    words = ["learn", "practice", "lead"]
    bot = c("0;34", "────════") + c("0;35", "▓▒░") + "   " + c("0;35", "  ┼  ").join(c("1;37", w) for w in words) + "   " + c("0;35", "░▒▓") + c("0;34", "════────")
    bot_vis = 8 + 3 + 3 + sum(map(len, words)) + 5 * (len(words) - 1) + 3 + 3 + 8

    lines = ["```ansi", "", center(top, top_vis), center(mid1, mid_vis), ""]
    lines += tag()
    lines += ["", center(mid2, mid_vis), center(bot, bot_vis), ""]
    lines.append(c("0;34", "═" * W))
    lines.append(row("RULES", "12 decisions", "LEVELS", "learn / practice / lead", "0;35"))
    lines.append(row("TOOLS", "any", "FORMAT", "agent skills", "0;35"))
    lines.append(section("DECISIONS"))
    for bl, name, skill in DECISIONS:
        lines.append("  " + c("1;35", f"{bl:<8}") + c("1;37", f"{name:<44}") + c("0;37", skill))
    lines.append(section("ACCOUNTABLE"))
    lines.append("")
    lines.append("  " + c("1;37", "the ai helps") + c("0;35", "  ┼  ") + c("1;37", "a person reads the diff") + c("0;35", "  ┼  ") + c("1;37", "a person merges"))
    lines.append("")
    lines.append(c("0;34", "─" * W))
    left, right = "  engineering-baseline.nfo", "free-kittens // purr // eof  "
    lines.append(c("2;37", left + " " * (W - len(left) - len(right)) + right))
    lines.append("```")
    lines.append("")
    lines.append(" ".join(BADGES))
    return "\n".join(lines) + "\n"


def main():
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "README.md")
    readme = open(path).read()
    # The banner is everything before the first Markdown heading.
    body = readme[readme.index("# Engineering baseline"):]
    new = banner() + "\n" + body
    if "--check" in sys.argv:
        if new != readme:
            sys.exit("README.md banner is out of date: run python3 scripts/banner.py")
        print("banner OK")
        return
    open(path, "w").write(new)


if __name__ == "__main__":
    main()
