"""Preview or append the global AgentContract instructions for this checkout."""

import argparse
import re
from pathlib import Path
from string import Template


ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "agent-contract"
AUTONOMY = ("A10", "A20", "A30", "A40", "A50", "A60")
TRANSPARENCY = ("T10", "T20", "T30", "T40", "T50", "T60", "T70")


def instructions(autonomy, transparency, updates):
    location = ROOT.as_posix()
    if any(char in location for char in "\r\n`"):
        raise ValueError("Use a checkout path without newlines or backticks.")
    required = [
        SKILL / "SKILL.md",
        SKILL / "updates.md",
        SKILL / "autonomy" / f"{autonomy}.md",
        SKILL / "transparency" / f"{transparency}.md",
    ]
    for path in required:
        if not path.is_file():
            raise ValueError(f"Missing contract file: {path}")

    template = ROOT / "templates" / "AGENTS.md"
    return Template(template.read_text(encoding="utf-8")).substitute(
        location=location, autonomy=autonomy, transparency=transparency, updates=updates,
    )


def install(target, block):
    if target.name != "AGENTS.md" or target.is_symlink():
        raise ValueError("Choose a regular AGENTS.md file or a new AGENTS.md path.")

    # Append without rewriting existing instructions, permissions or line endings.
    with target.open("a+b") as file:
        file.seek(0)
        original = file.read().decode("utf-8-sig")
        if "\x00" in original:
            raise ValueError("Expected a UTF-8 text file.")
        text = original.replace("\r\n", "\n")
        sections = re.split(r"(?m)(?=^[ \t]*#{1,6}[ \t]+)", text)
        existing = [
            part for part in sections
            if re.match(r"[ \t]*#+[ \t]+AgentContract\b", part, re.I)
        ]
        if existing:
            if len(existing) == 1 and existing[0].rstrip() == block.rstrip():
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
    parser.add_argument("--autonomy", choices=AUTONOMY, default="A30")
    parser.add_argument("--transparency", choices=TRANSPARENCY, default="T30")
    parser.add_argument("--updates", choices=("auto", "off"), default="auto")
    parser.add_argument(
        "--write", type=Path, metavar="AGENTS.md",
        help="Append to this global file. Omit to print a preview.",
    )
    args = parser.parse_args()
    try:
        block = instructions(args.autonomy, args.transparency, args.updates)
        if args.write:
            print(f"{install(args.write, block)}: {args.write}")
        else:
            print(block, end="")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
