"""Check the distributable skill, local links, and SVG assets using Python 3."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def validate():
    errors = []
    skill = (ROOT / "SKILL.md").read_text()
    if not skill.startswith("---\nname: tracetack\ndescription: "):
        errors.append("SKILL.md needs the expected name and description frontmatter.")
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        content = file.read_text()
        links = re.findall(r"\]\(([^)]+)\)|(?:src|href)=\"([^\"]+)\"", content)
        for pair in links:
            url = next(item for item in pair if item)
            if "://" in url or url.startswith("mailto:"):
                continue
            path, _, anchor = url.partition("#")
            target = file.parent / path if path else file
            if not target.exists():
                errors.append(f"{file.relative_to(ROOT)}: missing {url}")
                continue
            if anchor and re.fullmatch(r"L\d+", anchor):
                if int(anchor[1:]) > len(target.read_text().splitlines()):
                    errors.append(f"{file.relative_to(ROOT)}: missing line {url}")
            elif anchor and target.suffix == ".md":
                headings = [
                    re.sub(r"[^\w\- ]", "", line.lstrip("# ").lower()).replace(" ", "-")
                    for line in target.read_text().splitlines()
                    if line.startswith("#")
                ]
                if anchor not in headings:
                    errors.append(f"{file.relative_to(ROOT)}: missing anchor {url}")
        if content.count("<details>") != content.count("</details>"):
            errors.append(f"{file.relative_to(ROOT)}: unbalanced disclosure sections")
    for file in (ROOT / "assets").glob("*.svg"):
        try:
            ET.parse(file)
        except ET.ParseError as error:
            errors.append(f"{file.name}: {error}")
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print("Skill header, local links, Markdown anchors and SVG syntax checked.")
