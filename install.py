"""Preview or append global or project AgentContract settings."""

import argparse
import re
import stat
import sys
from pathlib import Path
from string import Template


ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "agent-contract"
AUTONOMY = ("A10", "A20", "A30", "A40", "A50", "A60")
TRANSPARENCY = ("T10", "T20", "T30", "T40", "T50", "T60", "T70")


def instructions(autonomy, transparency, updates, *, project=False):
    if not project:
        autonomy = autonomy or "A30"
        transparency = transparency or "T30"
        updates = updates or "auto"

    required = [SKILL / "SKILL.md", SKILL / "updates.md"]
    if autonomy:
        required.append(SKILL / "autonomy" / f"{autonomy}.md")
    if transparency:
        required.append(SKILL / "transparency" / f"{transparency}.md")
    for path in required:
        if not path.is_file():
            raise ValueError(f"Missing contract file: {path}")

    if project:
        lines = ["## AgentContract", "", "Inherit omitted levels from the global `AGENTS.md`."]
        if autonomy or transparency:
            lines.append("")
        if autonomy:
            lines.append(f"- Autonomy: {autonomy}")
        if transparency:
            lines.append(f"- Transparency: {transparency}")
        return "\n".join(lines) + "\n"

    location = ROOT.as_posix()
    if any(char in location for char in "\r\n`"):
        raise ValueError("Use a checkout path without newlines or backticks.")
    template = ROOT / "templates" / "AGENTS.md"
    return Template(template.read_text(encoding="utf-8")).substitute(
        location=location, autonomy=autonomy, transparency=transparency, updates=updates,
    )


def contract_sections(text):
    """Find AgentContract headings outside fenced Markdown examples."""
    sections = []
    active = False
    fence = ""
    for line in text.splitlines():
        marker = re.match(r" {0,3}(`{3,}|~{3,})(.*)", line)
        if marker:
            run, suffix = marker.groups()
            if not fence:
                fence = run
            elif run.startswith(fence) and not suffix.strip():
                fence = ""
        elif not fence:
            heading = re.match(r" {0,3}#{1,6}[ \t]+(.*)", line)
            if heading:
                title = re.sub(r"[ \t]+#+$", "", heading[1].strip())
                active = title.casefold() == "agentcontract"
                if active:
                    sections.append([])
        if active:
            sections[-1].append(line)
    if fence:
        raise ValueError("Close the unfinished Markdown code fence in AGENTS.md before installing.")
    return ["\n".join(section).rstrip() for section in sections]


def install(target, block):
    if target.name != "AGENTS.md":
        raise ValueError("Choose a file named AGENTS.md.")
    try:
        info = target.lstat()
    except FileNotFoundError:
        pass
    else:
        if not stat.S_ISREG(info.st_mode) or info.st_nlink > 1:
            raise ValueError("Choose a regular AGENTS.md file without links.")

    # Append without rewriting existing instructions, permissions or line endings.
    with target.open("a+b") as file:
        file.seek(0)
        original = file.read().decode("utf-8-sig")
        if "\x00" in original:
            raise ValueError("Expected a UTF-8 text file.")
        text = original.replace("\r\n", "\n")
        existing = contract_sections(text)
        if existing:
            if existing == [block.rstrip()]:
                return "Already installed"
            raise ValueError("AgentContract already configured. Edit its existing section.")

        newline = "\r\n" if "\r\n" in original else "\n"
        separator = ""
        if text and not text.endswith("\n\n"):
            separator = "\n" if text.endswith("\n") else "\n\n"
        file.write((separator + block).replace("\n", newline).encode("utf-8"))
    return "Installed"


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "--project", action="store_true",
        help="Write only project overrides. Omitted levels follow the global file.",
    )
    parser.add_argument("--autonomy", type=str.upper, choices=AUTONOMY)
    parser.add_argument("--transparency", type=str.upper, choices=TRANSPARENCY)
    parser.add_argument("--updates", choices=("auto", "off"), help="Global installs only.")
    parser.add_argument(
        "--write", type=Path, metavar="AGENTS.md",
        help="Append to this file. Omit to print a preview.",
    )
    args = parser.parse_args()
    if args.project and args.updates is not None:
        parser.error("--updates applies only to global installations.")
    try:
        block = instructions(args.autonomy, args.transparency, args.updates, project=args.project)
        if args.write:
            print(f"{install(args.write, block)}: {args.write}")
        else:
            print(block, end="")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    # Redirected Windows streams can default to a legacy encoding.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
