"""Small offline CC0 creatures for the reading illustrations.

The shipped sprites are reduced copies of the original Kenney artwork, or
assemblies of its original Monster Builder parts.  Their source PNGs, recipes,
licenses and SHA-256 hashes live in ``../reading/art``.  Ordinary diagram builds
use only the Python standard library; Pillow is needed only for ``--rebuild``.
"""
from __future__ import annotations

import argparse
import base64
from collections import Counter
from copy import deepcopy
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import struct


ART_ROOT = Path(__file__).resolve().parents[1] / "reading" / "art"
MIN_CREATURES = 2
MAX_CREATURES = 7


@lru_cache(maxsize=1)
def _manifest() -> dict:
    return json.loads((ART_ROOT / "manifest.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def _collection_metadata() -> dict:
    return json.loads((ART_ROOT / "collection-links.json").read_text(encoding="utf-8"))


def get_collections() -> tuple[dict, ...]:
    """Return provenance records for the collection links at the reading index.

    No credits or links are added to individual pictures by this module.
    Callers receive copies, so editing a returned record cannot change the bank.
    """
    return tuple(deepcopy(_collection_metadata()["collections"]))


def _digest(seed: str, category: str, identifier: str) -> bytes:
    # Lengths remove ambiguity even if an authored seed itself contains a NUL.
    fields = (seed, category, identifier)
    data = b"".join(len(value.encode("utf-8")).to_bytes(4, "big")
                    + value.encode("utf-8") for value in fields)
    return hashlib.sha256(data).digest()


def _checked_bytes(record: dict) -> bytes:
    data = (ART_ROOT / record["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != record["sha256"]:
        raise ValueError(f"Reading art checksum mismatch: {record['path']}")
    return data


@lru_cache(maxsize=None)
def _data_uri(path: str, sha256: str) -> str:
    data = _checked_bytes({"path": path, "sha256": sha256})
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


def get_creatures(seed: str, count: int) -> list[dict]:
    """Select 2--7 distinct creatures deterministically from all three packs.

    A seeded collection order is interleaved, so even a two-creature picture
    uses two packs; three or more creatures use all three.  Per-picture pack
    counts differ by at most one.  Independently seeded asset ordering spreads
    use across each pack without mutable state or Python's randomized hash.
    Use the same language-independent figure seed in both reading editions.

    Each result contains ``id``, ``collection``, ``data_uri``, ``width`` and
    ``height``.  These tightly cropped sprites are intended for an SVG image
    approximately 30 native drawing units high, preserving their aspect ratio.
    """
    if not isinstance(seed, str):
        raise TypeError("A reading art seed must be a string")
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("The reading art count must be an integer")
    if not MIN_CREATURES <= count <= MAX_CREATURES:
        raise ValueError("A reading illustration needs two to seven creatures")

    groups: dict[str, list[dict]] = {}
    for item in _manifest()["creatures"]:
        groups.setdefault(item["collection"], []).append(item)
    collections = sorted(groups, key=lambda name: _digest(seed, "collection", name))
    for name in collections:
        groups[name].sort(key=lambda item: _digest(seed, "creature", item["id"]))

    selected = []
    for index in range(count):
        name = collections[index % len(collections)]
        item = groups[name][index // len(collections)]
        selected.append({
            "id": item["id"],
            "collection": name,
            "data_uri": _data_uri(item["path"], item["sha256"]),
            "width": item["width"],
            "height": item["height"],
        })
    return selected


def verify_assets() -> dict:
    """Check all bundled source, sprite and license bytes without the network."""
    manifest = _manifest()
    metadata = _collection_metadata()
    _checked_bytes(metadata["license_text"])
    collection_ids = {item["id"] for item in metadata["collections"]}
    if len(collection_ids) < 3:
        raise ValueError("The creature bank needs at least three collections")
    for collection in metadata["collections"]:
        if collection["license"] != "CC0-1.0":
            raise ValueError(f"A creature collection is not CC0: {collection['id']}")
        _checked_bytes({"path": collection["license_file"],
                        "sha256": collection["license_sha256"]})

    source_ids = set()
    for source in manifest["sources"]:
        if source["id"] in source_ids or source["collection"] not in collection_ids:
            raise ValueError(f"Invalid creature source: {source['id']}")
        source_ids.add(source["id"])
        _checked_bytes(source)

    creature_ids = set()
    encoded_sizes = []
    for item in manifest["creatures"]:
        if item["id"] in creature_ids or item["collection"] not in collection_ids:
            raise ValueError(f"Invalid creature: {item['id']}")
        creature_ids.add(item["id"])
        if not set(item["sources"]) <= source_ids:
            raise ValueError(f"Unknown original source for creature: {item['id']}")
        data = _checked_bytes(item)
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"A creature is not a PNG: {item['id']}")
        if struct.unpack(">II", data[16:24]) != (item["width"], item["height"]):
            raise ValueError(f"Incorrect creature dimensions: {item['id']}")
        encoded_sizes.append(len(_data_uri(item["path"], item["sha256"])))

    return {
        "collections": len(collection_ids),
        "creatures": len(creature_ids),
        "creatures_per_collection": dict(Counter(item["collection"]
                                                 for item in manifest["creatures"])),
        "original_files": len(source_ids),
        "sprite_bytes": sum((ART_ROOT / item["path"]).stat().st_size
                            for item in manifest["creatures"]),
        "mean_data_uri_bytes": round(sum(encoded_sizes) / len(encoded_sizes), 1),
        "max_data_uri_bytes": max(encoded_sizes),
    }


def rebuild_assets() -> dict:
    """Rebuild the small PNGs from bundled originals and manifest recipes.

    This optional authoring operation uses Pillow.  It performs only cropping,
    resizing, palette reduction and placement of the original artwork;
    it draws no replacement characters and fetches no remote resources.
    """
    from PIL import Image, __version__ as pillow_version

    manifest = deepcopy(_manifest())
    sources = {item["id"]: item for item in manifest["sources"]}
    for source in sources.values():
        _checked_bytes(source)

    def original(identifier):
        return Image.open(io.BytesIO(_checked_bytes(sources[identifier]))).convert("RGBA")

    for item in manifest["creatures"]:
        recipe = item["recipe"]
        if recipe["type"] == "image":
            drawing = original(recipe["source"])
        elif recipe["type"] == "parts":
            drawing = Image.new("RGBA", tuple(recipe["canvas"]))
            for layer in recipe["layers"]:
                part = original(layer["source"])
                if layer.get("mirror", False):
                    part = part.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                scale = layer.get("scale", 1)
                if scale != 1:
                    part = part.resize((max(1, round(part.width * scale)),
                                        max(1, round(part.height * scale))),
                                       Image.Resampling.LANCZOS)
                drawing.alpha_composite(part, tuple(layer["xy"]))
        else:
            raise ValueError(f"Unknown creature recipe: {recipe['type']}")

        bounds = drawing.getchannel("A").getbbox()
        if bounds is None:
            raise ValueError(f"An empty creature cannot be used: {item['id']}")
        drawing = drawing.crop(bounds)
        height = manifest["rendering"]["height"]
        width = max(1, round(drawing.width * height / drawing.height))
        drawing = drawing.resize((width, height), Image.Resampling.LANCZOS)
        drawing = drawing.quantize(colors=manifest["rendering"]["palette_colors"],
                                   method=Image.Quantize.FASTOCTREE,
                                   dither=Image.Dither.NONE)
        output = io.BytesIO()
        drawing.save(output, format="PNG", optimize=True)
        data = output.getvalue()
        destination = ART_ROOT / item["path"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        item.update(width=width, height=height, bytes=len(data),
                    sha256=hashlib.sha256(data).hexdigest())

    manifest["rendering"]["pillow_version"] = pillow_version
    (ART_ROOT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    _manifest.cache_clear()
    _data_uri.cache_clear()
    return verify_assets()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--verify", action="store_true", help="verify bundled hashes (default)")
    action.add_argument("--rebuild", action="store_true", help="rebuild sprites offline with Pillow")
    args = parser.parse_args()
    print(json.dumps(rebuild_assets() if args.rebuild else verify_assets(), indent=2))


if __name__ == "__main__":
    main()
