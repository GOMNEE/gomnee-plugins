"""Protect the three distribution formats, including the files Git actually installs."""

import json
import unittest

from codex_package import ROOT, SOURCE, TARGET, build, differences
from package import MCP_URL, collect_source


def read(path):
    return json.loads(path.read_bytes())


class CodexPackageTests(unittest.TestCase):
    def test_committed_package_is_current(self):
        changed, extra = differences(build())
        self.assertEqual(extra, [], "Remove stale files from plugins/gomnee-codex")
        self.assertEqual(changed, [], "Run python3 scripts/codex_package.py")

    def test_codex_installs_a_separate_native_package_under_the_existing_id(self):
        marketplace = read(ROOT / ".agents/plugins/marketplace.json")
        entry, = marketplace["plugins"]
        self.assertEqual(f'{entry["name"]}@{marketplace["name"]}', "gomnee@gomnee")
        self.assertEqual(entry["source"], {"source": "local", "path": "./plugins/gomnee-codex"})
        self.assertEqual(entry["policy"]["installation"], "AVAILABLE")
        self.assertEqual(entry["policy"]["authentication"], "ON_INSTALL")
        self.assertFalse((TARGET / "plugin.json").exists(), "Portable manifest shadows native MCP")
        self.assertFalse((TARGET / "mcp.json").exists())
        self.assertFalse((TARGET / ".claude-plugin").exists())
        native = read(TARGET / ".codex-plugin/plugin.json")
        self.assertEqual(native["name"], entry["name"])
        self.assertEqual(native["skills"], "./skills/")
        self.assertEqual(native["mcpServers"], "./.mcp.json")
        self.assertEqual(read(TARGET / ".mcp.json"), {
            "mcpServers": {"gomnee": {"type": "http", "url": MCP_URL}},
        })

    def test_shared_content_and_onboarding_are_preserved(self):
        files, manifest, _ = collect_source(SOURCE)
        native = read(TARGET / ".codex-plugin/plugin.json")
        self.assertEqual(native["version"], manifest["version"])
        openai = manifest["extensions"]["com.openai"]
        self.assertEqual(native["interface"], openai["interface"])
        self.assertEqual(native["extensions"]["com.openai"]["onboardingSkill"],
                         openai["onboardingSkill"])
        for name, data in files.items():
            if name not in ("plugin.json", "mcp.json"):
                with self.subTest(path=name):
                    self.assertEqual((TARGET / name).read_bytes(), data)

    def test_catalog_includes_publications_social_and_discovery(self):
        names = set(read(ROOT / "contract/gomnee-server.json")["toolNames"])
        self.assertLessEqual({"gomnee_list_publications", "gomnee_list_social_posts",
                              "gomnee_list_workspaces", "gomnee_guide",
                              "gomnee_get_proposal_status"}, names)
        self.assertFalse(any(name.endswith("review_connection") for name in names))
        self.assertGreaterEqual(sum("_social_" in name for name in names), 15)

    def test_claude_still_uses_its_own_loopback_registration(self):
        self.assertFalse((SOURCE / ".codex-plugin").exists())
        servers = read(SOURCE / ".mcp.json")["mcpServers"]
        self.assertEqual(list(servers), ["gomnee"])
        self.assertEqual(servers["gomnee"]["url"], MCP_URL)
        self.assertEqual(servers["gomnee"]["type"], "http")
        oauth = servers["gomnee"]["oauth"]
        self.assertTrue(oauth["clientId"])
        self.assertEqual(oauth["callbackPort"], 5556)


if __name__ == "__main__":
    unittest.main()
