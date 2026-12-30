import unittest
from pathlib import Path


class BmadApiContractTests(unittest.TestCase):
    def test_packaged_guidance_matches_standalone_skill(self):
        root = Path(__file__).resolve().parents[1]
        standalone = root / "skills/designing-api-contract/SKILL.md"
        packaged = root / "plugins/jho-bmad/skills/jho-api-contract/references/designing-api-contract.md"

        # The plugin supplies its own frontmatter and reuses the standalone skill body.
        _, _, body = standalone.read_text(encoding="utf-8").split("---", 2)
        self.assertEqual(packaged.read_text(encoding="utf-8"), body.lstrip("\n"))
