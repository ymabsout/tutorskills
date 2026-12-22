import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
LINK = re.compile(r"\]\((?!https?:|#)([^)#]+)\)")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    return dict(line.split(": ", 1) for line in match[1].splitlines() if ": " in line)


def check():
    errors = []
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for folder in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        path = folder / "SKILL.md"
        if not path.exists():
            errors.append(f"{folder.name}: SKILL.md is missing")
            continue
        text = path.read_text(encoding="utf-8")
        fields = frontmatter(text)
        name, description = fields.get("name", ""), fields.get("description", "")
        if name != folder.name or not NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{folder.name}: invalid name '{name}'")
        if not 1 <= len(description) <= 1024:
            errors.append(f"{folder.name}: description must be 1-1024 characters")
        if ": " in description:
            errors.append(f"{folder.name}: ': ' in the description breaks YAML")
        if len(text.splitlines()) > 150:
            errors.append(f"{folder.name}: SKILL.md is over 150 lines")
        if f"(skills/{name}/)" not in readme:
            errors.append(f"{folder.name}: not listed in README.md")
    for path in ROOT.rglob("*.md"):
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if not (path.parent / target).exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
    versions = set()
    for manifest in (".claude-plugin", ".codex-plugin"):
        data = json.loads((ROOT / manifest / "plugin.json").read_text(encoding="utf-8"))
        versions.add(data["version"])
    if len(versions) != 1:
        errors.append(f"plugin versions differ: {sorted(versions)}")
    return errors


if __name__ == "__main__":
    problems = check()
    print("\n".join(problems) or "All skills are valid")
    sys.exit(bool(problems))
