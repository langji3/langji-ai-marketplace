"""Validate catalog registrations and published snapshots offline."""
import argparse
import json
from pathlib import Path
import re

from validate_code_simplifier import read_json, validate as validate_code_simplifier


def entries(path):
    result = {}
    for entry in read_json(path)["plugins"]:
        name = entry["name"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in result:
            raise ValueError(f"{path}: invalid or duplicate plugin name {name!r}")
        result[name] = entry
    return result


def validate_marketplace(root):
    catalog = entries(root / "catalog/plugins.json")
    published = {}
    registered = []
    for name, entry in catalog.items():
        status = entry.get("status", "published")
        if status == "registered":
            if "version" in entry:
                raise ValueError(f"{name}: unreleased registration has a published version")
            registered.append(name)
        elif status == "published":
            published[name] = entry
        else:
            raise ValueError(f"{name}: unknown catalog status {status!r}")

    # Registering a name does not publish an installable version.
    snapshots = {p.name for p in (root / "plugins").iterdir() if p.is_dir()}
    records = {p.stem for p in (root / "catalog/releases").glob("*.json")}
    for label, actual in (("plugins/", snapshots), ("catalog/releases/", records)):
        if actual != published.keys():
            raise ValueError(f"{label}: differs from published catalog: {sorted(actual ^ published.keys())}")

    for tool, index, manifest in (
        ("codex", ".agents/plugins/marketplace.json", ".codex-plugin/plugin.json"),
        ("claude-code", ".claude-plugin/marketplace.json", ".claude-plugin/plugin.json"),
    ):
        available = entries(root / index)
        expected = {n for n, e in published.items() if tool in e["tools"]}
        if available.keys() != expected:
            raise ValueError(f"{index}: differs from published catalog: {sorted(available.keys() ^ expected)}")
        for name, listing in available.items():
            version = published[name]["version"]
            rel = f"./plugins/{name}"
            source = {"source": "local", "path": rel} if tool == "codex" else rel
            package = read_json(root / "plugins" / name / manifest)
            if (listing["source"] != source or package["name"] != name or package["version"] != version
                    or (tool == "claude-code" and listing["version"] != version)):
                raise ValueError(f"{index}: {name} differs from snapshot")

    if "code-simplifier" in published:
        validate_code_simplifier(root)
    return {"published": sorted(published), "registered": sorted(registered)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        print(json.dumps(validate_marketplace(args.root), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Marketplace validation failed: {exc}\n")
