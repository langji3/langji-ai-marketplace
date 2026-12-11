"""Validate catalog registrations and published snapshots offline."""
import argparse
import json
from pathlib import Path
import re
from stat import FILE_ATTRIBUTE_REPARSE_POINT

from validate_code_simplifier import digest, read_json, validate as validate_code_simplifier


def entries(path):
    result = {}
    for entry in read_json(path)["plugins"]:
        name = entry["name"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in result:
            raise ValueError(f"{path}: invalid or duplicate plugin name {name!r}")
        result[name] = entry
    return result


def validate_release(root, name, entry):
    record = read_json(root / "catalog/releases" / f"{name}.json")
    if (record.get("schemaVersion") != 1 or record.get("plugin") != name
            or record.get("sourceRepository") != entry["sourceRepository"]
            or record.get("version") != entry["version"]):
        raise ValueError(f"{name}: release identity differs from catalog")
    if not re.fullmatch(r"[0-9a-f]{40}", record.get("sourceCommit", "")):
        raise ValueError(f"{name}: expected a full source commit")
    if record.get("hashAlgorithm") != "sha256-text-lf-utf8-v1":
        raise ValueError(f"{name}: unsupported hash algorithm")

    directory = root / "plugins" / name
    actual = {}
    pending = [directory]
    while pending:
        path = pending.pop()
        if path.is_symlink() or getattr(path.lstat(), "st_file_attributes", 0) & FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"{name}: linked snapshot path {path}")
        if path.is_dir():
            pending.extend(path.iterdir())
        elif path.is_file():
            actual[path.relative_to(directory).as_posix()] = digest(path.read_bytes())
        else:
            raise ValueError(f"{name}: unexpected snapshot path {path}")
    if actual != record.get("files"):
        raise ValueError(f"{name}: snapshot differs from recorded source contents")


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

    for name, entry in published.items():
        if name == "code-simplifier":
            validate_code_simplifier(root)
        else:
            validate_release(root, name, entry)
    return {"published": sorted(published), "registered": sorted(registered)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        print(json.dumps(validate_marketplace(args.root), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Marketplace validation failed: {exc}\n")
