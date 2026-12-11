"""A catalog registration must remain distinct from an installable release."""
import json
import hashlib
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

    def test_unrecorded_change_to_published_skill_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            name = "sample-plugin"
            version = "1.0.0"
            repository = "https://example.com/sample-plugin"
            directory = root / "plugins" / name
            skill = directory / "skills" / name / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_bytes(b"Published instructions.\n")
            manifest = {"name": name, "version": version}
            manifest_path = directory / ".codex-plugin/plugin.json"
            manifest_path.parent.mkdir()
            manifest_path.write_bytes(json.dumps(manifest).encode())
            files = {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                     for p in (skill, manifest_path)}
            for rel, contents in {
                "catalog/plugins.json": {"plugins": [dict(manifest, sourceRepository=repository, tools=["codex"])]},
                f"catalog/releases/{name}.json": {
                    "schemaVersion": 1, "plugin": name, "version": version, "sourceRepository": repository,
                    "sourceCommit": "1" * 40, "hashAlgorithm": "sha256-text-lf-utf8-v1", "files": files,
                },
                ".agents/plugins/marketplace.json": {"plugins": [
                    {"name": name, "source": {"source": "local", "path": f"./plugins/{name}"}},
                ]},
                ".claude-plugin/marketplace.json": {"plugins": []},
            }.items():
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(contents), encoding="utf-8")
            self.assertEqual(validate_marketplace(root)["published"], [name])
            skill.write_bytes(b"Different instructions.\n")
            with self.assertRaisesRegex(ValueError, "snapshot differs"):
                validate_marketplace(root)
