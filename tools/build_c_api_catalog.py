#!/usr/bin/env python3
"""Project binding packages onto the 'Optional functions' section of the C API guide.

Only captions, article choices and display order are editorial. The inventory,
component membership and example destinations follow the public LMX catalog.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEGIN = '<a id="catalog-groups"></a>'
END = '<a id="python"></a>'
ROW = re.compile(r"^\| ([^|]+?) \| \[[^]]+\]\(\.\./\.\./docs/core_catalog/bindings/([\w-]+)\.help\.lm2\)")
CLIENT = re.compile(r"^\| ([^|]+?) \| \[[^]]+\]\((db-[\w-]+\.(?:en|ru)\.md)\)")
LANGUAGES = ("ru", "en")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def inventory(root):
    catalog = root / "docs/core_catalog"
    summary = load(catalog / "catalog_summary.json")
    packages = defaultdict(dict)
    for component in summary["components"]:
        stem = Path(component["catalog"]).stem
        for package in component["packages"]:
            slug = package.replace("\\", "-").replace(".", "-")
            packages[slug][stem] = component["component"]
    return packages


def operator_labels(folder, lang):
    """Include split operator pages. A component may have a different role in each package."""
    labels = defaultdict(set)
    for page in folder.glob(f"*.{lang}.md"):
        group = page.name.split(".")[0].split("--")[0]
        with page.open(encoding="utf-8") as stream:
            for line in stream:
                match = ROW.match(line)
                if match:
                    labels[group, match[2]].add(match[1])
    # Some subpages list several bundled libraries. Prefer the short name.
    return {key: min(names, key=lambda s: (len(s), s)) for key, names in labels.items()}


def example_links(root, group, components, labels, lang):
    if group == "db-client":
        page = root / f"html/operators/db-client.{lang}.md"
        return [f"[{m[1]}](operators/{m[2]}#example)"
                for line in page.read_text(encoding="utf-8").splitlines() if (m := CLIENT.match(line))]
    links = []
    for stem, component in components.items():
        label = labels.get((group, stem), component.split(":")[-1])
        suffix = "ru.md" if lang == "ru" else "md"
        path = f"docs/core_catalog/bindings/help/{stem}.{suffix}"
        # A declared component may not have a worked example yet.
        file = root / path
        if file.is_file():
            with file.open(encoding="utf-8") as source:
                anchor = '#example' if '<a id="example">' in source.read(4096) else ''
            item = f"[{label}](../{path}{anchor})"
        else:
            item = label
        links.append(((component != "base:curl", label.casefold(), stem), item))
    return [link for _, link in sorted(links)]


def render(root, lang, packages, sections, topics):
    labels = operator_labels(root / "html/operators", lang)
    leaves = {leaf["id"]: leaf for leaf in topics["leaves"]}
    remaining = set(packages)
    if (root / f"html/operators/db-client.{lang}.md").is_file():
        remaining.add("db-client")
    blocks = []
    for section in sections + [{"ru": "Другие библиотеки", "en": "Other libraries",
                                 "items": None}]:
        items = section["items"]
        if items is None:
            items = dict.fromkeys(sorted(remaining), {})
        rows = []
        for group, entry in items.items():
            if group not in remaining:
                continue
            remaining.remove(group)
            components = packages.get(group, {})
            page = f"operators/{group}.{lang}.md"
            file = root / "html" / page
            action = entry.get(lang, group)
            if file.is_file():
                if lang not in entry:
                    with file.open(encoding="utf-8") as source:
                        action = source.readline().strip().removeprefix("# ") or group
                action = f"[{action}]({page})"
            libraries = example_links(root, group, components, labels, lang)
            row = "- " + action
            if libraries:
                row += " — " + ", ".join(libraries)
            # New packages get a subject from their existing 'Further reading' route.
            topic = entry.get("topic") or next((topics["component_to_leaf"][key]
                for key in sorted(components.values()) if key in topics["component_to_leaf"]), None)
            if topic:
                dest = f"reading/{topic}.{lang}.md"
                if topic not in leaves or not (root / "html" / dest).is_file():
                    raise ValueError(f"{group}: missing reading topic {topic} ({lang})")
                title = entry.get("reading_" + lang, leaves[topic]["title_" + lang])
                row += f" · [{title}]({dest}#reading-content)"
            rows.append(row)
        if rows:
            blocks.append("\n".join(["<details>", f"<summary>{section[lang]}</summary>", "",
                                     *rows, "", "</details>"]))
    return "\n\n".join(blocks)


def refresh(root=ROOT, *, destination=None, check=False):
    """For Pages, change only the staged guides. For local regeneration, change the sources."""
    root = Path(root)
    target = Path(destination) if destination else root
    sections = load(root / "tools/c_api_topics.json")
    keys = [key for section in sections for key in section["items"]]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate package in tools/c_api_topics.json")
    packages = inventory(root)
    topics = load(root / "docs/core_catalog/reading/topics.json")
    changes = {}
    for lang in LANGUAGES:
        path = target / f"html/c-api.{lang}.md"
        source = path.read_text(encoding="utf-8")
        if source.count(BEGIN) != 1 or source.count(END) != 1 or source.index(BEGIN) >= source.index(END):
            raise ValueError(f"{path}: expected catalog-groups before python")
        body = render(root, lang, packages, sections, topics)
        output = source[:source.index(BEGIN) + len(BEGIN)] + "\n\n" + body + "\n\n" + source[source.index(END):]
        if output != source:
            changes[path] = output
    if check and changes:
        raise ValueError("C API catalog is stale. Run python3 tools/build_c_api_catalog.py")
    for path, output in changes.items():
        path.write_text(output, encoding="utf-8", newline="\n")
    return {"packages": len(packages), "components": len({k for group in packages.values() for k in group}),
            "memberships": sum(map(len, packages.values())), "changed": len(changes)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on a stale section without writing files")
    print(json.dumps(refresh(check=parser.parse_args().check)))
