"""The guides file is what the Gomnee server serves through gomnee_guide."""

import re
import unittest

from guides import PLUGIN, TARGET, build, render


class GuidesTests(unittest.TestCase):
    def test_committed_file_is_current(self):
        # On a difference: run python3 scripts/guides.py, commit the file and
        # copy it to the Gomnee product repository.
        self.assertEqual(TARGET.read_text(), render())

    def test_every_skill_is_a_guide_and_every_link_resolves(self):
        guides = build()
        self.assertEqual([guide["name"] for guide in guides["guides"]],
                         sorted(path.name for path in (PLUGIN / "skills").iterdir() if path.is_dir()))
        for path, text in guides["files"].items():
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+\.md)(?:#[^)]*)?\)", text):
                target = (PLUGIN / path).parent.joinpath(link).resolve().relative_to(PLUGIN.resolve())
                self.assertIn(target.as_posix(), guides["files"], f"{path}: {link}")


if __name__ == "__main__":
    unittest.main()
