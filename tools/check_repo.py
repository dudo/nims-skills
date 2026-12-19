"""Check repository-local skill format, links, and example replay."""
import re
from pathlib import Path
from replay import read_log, replay

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".agents" / "skills"

def main():
    files = sorted(SKILL_ROOT.glob("*/SKILL.md"))
    assert files, "No skill files"
    names = set()
    for path in files:
        contents = path.read_text(encoding="utf-8")
        match = re.match(r"^---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n\n", contents)
        assert match, f"Invalid frontmatter: {path}"
        name, _ = match.groups()
        assert name == path.parent.name and len(name) <= 64, f"Name mismatch: {path}"
        assert name not in names, f"Duplicate skill: {name}"
        names.add(name)
        assert len(contents.splitlines()) < 500, f"Skill too long: {path}"
        assert "## Output" in contents and "## Gate" in contents, f"Missing contract: {path}"
    for path in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" in link or link.startswith("#"):
                continue
            assert (path.parent / link.split("#")[0]).exists(), f"Broken link {link}: {path}"
    state = replay(read_log(ROOT / "examples/earthquake.jsonl"))
    print(f"Validated {len(names)} project skills, local links, and {state['event_count']} synthetic events.")
    print("This is not STE compliance, doctrine certification, or operational validation.")

if __name__ == "__main__":
    main()
