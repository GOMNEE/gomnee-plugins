"""Generate the self-contained Codex Git install from the reviewed plugin files."""

import argparse
import json
from pathlib import Path

from package import IDENTITY_FIELDS, MCP_URL, collect_source

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins" / "gomnee"
TARGET = ROOT / "plugins" / "gomnee-codex"


def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def build():
    files, manifest, _ = collect_source(SOURCE)
    # A portable root manifest wins over .codex-plugin/plugin.json and makes
    # Codex apply its shared Agent Plugin tool budget (openai/codex#44308).
    del files["plugin.json"], files["mcp.json"]
    openai = manifest["extensions"]["com.openai"]
    files[".codex-plugin/plugin.json"] = encode({
        **{key: manifest[key] for key in IDENTITY_FIELDS},
        "skills": "./skills/",
        "mcpServers": "./.mcp.json",
        "interface": openai["interface"],
        "extensions": {"com.openai": {"onboardingSkill": openai["onboardingSkill"]}},
    })
    # Codex discovers OAuth itself. Claude and hosted ChatGPT use different clients.
    files[".mcp.json"] = encode({
        "mcpServers": {"gomnee": {"type": "http", "url": MCP_URL}},
    })
    return files


def differences(files, target=TARGET):
    paths = {path.relative_to(target).as_posix()
             for path in target.rglob("*") if not path.is_dir() or path.is_symlink()}
    if target.is_symlink() or any((target / name).is_symlink() for name in paths):
        raise ValueError(f"Symlinks are not supported in {target}")
    changed = {name for name, data in files.items()
               if name not in paths or (target / name).read_bytes() != data}
    return sorted(changed), sorted(paths - files.keys())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing files")
    args = parser.parse_args()
    files = build()
    changed, extra = differences(files)
    if extra:
        raise SystemExit("Remove unexpected files from plugins/gomnee-codex: " + ", ".join(extra))
    if args.check and changed:
        raise SystemExit("Run python3 scripts/codex_package.py to update: " + ", ".join(changed))
    for name in changed:
        path = TARGET / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(files[name])


if __name__ == "__main__":
    main()
