"""Build contract/gomnee-guides.json: the skill text the Gomnee server serves.

A client that cannot install this plugin (any MCP client that is not Claude
or ChatGPT with the plugin) reads the same skills from the server, through
the gomnee_guide tool. This repository stays the one source. Run this after
changing a skill, commit the file, then copy it to
apps/web/src/external-api/mcp-guides.json in the Gomnee product repository.

    python3 scripts/guides.py          # write the file
    python3 scripts/guides.py --check  # fail if the file is out of date
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "gomnee"
TARGET = ROOT / "contract" / "gomnee-guides.json"


def build():
    manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
    guides = []
    for skill in sorted(path for path in (PLUGIN / "skills").iterdir() if path.is_dir()):
        frontmatter = re.match(r"\A---\n([\s\S]*?)\n---\n", (skill / "SKILL.md").read_text())
        description = re.search(r"(?m)^description: (.+)$", frontmatter[1])[1].strip()
        guides.append({"name": skill.name, "description": description})
    files = {
        path.relative_to(PLUGIN).as_posix(): path.read_text()
        for path in sorted([*(PLUGIN / "skills").rglob("*.md"), *(PLUGIN / "references").rglob("*.md")])
    }
    return {
        "schemaVersion": "gomnee_guides_v1",
        "pluginVersion": manifest["version"],
        "guides": guides,
        "files": files,
    }


def render():
    return json.dumps(build(), indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if TARGET.read_text() == render() else "contract/gomnee-guides.json is out of date")
    TARGET.write_text(render())
