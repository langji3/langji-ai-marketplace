"""A catalog registration must remain distinct from an installable release."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_marketplace import validate_marketplace


class RegistrationTests(unittest.TestCase):
    def test_registered_name_cannot_appear_in_installer(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "plugins").mkdir()
            for path, value in {
                "catalog/plugins.json": [{"name": "future-plugin", "status": "registered"}],
                ".agents/plugins/marketplace.json": [{"name": "future-plugin"}],
                ".claude-plugin/marketplace.json": [],
            }.items():
                target = root / path
                target.parent.mkdir(parents=True)
                target.write_text(json.dumps({"plugins": value}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "differs from published catalog"):
                validate_marketplace(root)
