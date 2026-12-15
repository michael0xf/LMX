"""Small offline CC0 space creatures and worlds for the reading illustrations.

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
CHARACTER_KINDS = frozenset({'alien', 'visitor', 'slime'})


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


@lru_cache(maxsize=1)
def _selection_deck() -> tuple[dict, ...]:
    """Interleave collections proportionally to their number of unique sprites.

    The former equal-pack selection repeated the small Jumper group on almost
    every page. This fixed deck gives each individual sprite the same share.
    Featured original designs lead the deck, rather than receiving a rule tied
    to one particular documentation topic.
    """
    groups = {}
    featured = _manifest().get('selection', {}).get('featured', [])
    for item in _manifest()['creatures']:
        groups.setdefault(item['collection'], []).append(item)
    for name in groups:
        groups[name].sort(key=lambda item: _digest('space-art-v2', name, item['id']))
    deck = []
    for name, items in groups.items():
        for index, item in enumerate(items):
            deck.append(((index + .5) / len(items), name, item))
    deck.sort(key=lambda entry: (entry[0], entry[1]))
    by_id = {item['id']: item for _, _, item in deck}
    return tuple([by_id[ident] for ident in featured] +
                 [item for _, _, item in deck if item['id'] not in featured])


@lru_cache(maxsize=1)
def _selection_stride() -> int:
    """Reserve enough disjoint slots to repair even a two-character picture.

    Every window must contain characters from at least two collections. The
    current bank needs nine positions. Repairs stay inside that reservation,
    so consecutive figures cannot borrow a hero from each other's blocks.
    """
    deck = _selection_deck()
    for size in range(MAX_CREATURES, len(deck)+1):
        if all(len({deck[(start+offset) % len(deck)]['collection']
                    for offset in range(size)
                    if deck[(start+offset) % len(deck)]['kind'] in CHARACTER_KINDS}) >= 2
               for start in range(len(deck))):
            return size
    raise ValueError('The space-art bank needs characters from two collections')


def get_creatures(seed: str, count: int) -> list[dict]:
    """Select 2--7 distinct decorations, with two characters and two collections.

    A fixed deck spreads use across the individual artworks. Consecutive
    figure numbers in a topic take separate reserved blocks, so a page
    does not repeat a hero just because one source pack is small. Complete
    animals, bunnies and hurt poses are absent from the bank. Use the same
    language-independent figure seed in both reading editions.

    Each result contains ``id``, ``collection``, ``kind``, ``data_uri``, ``width`` and
    ``height``.  These tightly cropped sprites are intended for an SVG image
    approximately 30 native drawing units high, preserving their aspect ratio.
    """
    if not isinstance(seed, str):
        raise TypeError("A reading art seed must be a string")
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("The reading art count must be an integer")
    if not MIN_CREATURES <= count <= MAX_CREATURES:
        raise ValueError("A reading illustration needs two to seven creatures")

    deck = _selection_deck()
    stride = _selection_stride()
    topic, sep, number = seed.rpartition(':')
    if sep and number.isdigit():
        start = (int.from_bytes(_digest(topic, 'page', 'offset')[:8], 'big') +
                 (int(number)-1)*stride) % len(deck)
    else:
        start = int.from_bytes(_digest(seed, 'figure', 'offset')[:8], 'big') % len(deck)
    candidates = [deck[(start+index) % len(deck)] for index in range(stride)]
    selected = candidates[:count]
    # Planets and the cloud are scenery, not additional characters. Preserve
    # the initial selection whenever it already meets both requirements.
    while sum(item['kind'] in CHARACTER_KINDS for item in selected) < 2:
        replace = next(index for index in range(len(selected)-1, -1, -1)
                       if selected[index]['kind'] not in CHARACTER_KINDS)
        chosen_ids = {item['id'] for item in selected}
        selected[replace] = next(item for item in candidates[count:]
                                 if item['id'] not in chosen_ids
                                 and item['kind'] in CHARACTER_KINDS)
    if len({item['collection'] for item in selected}) < 2:
        selected[-1] = next(item for item in candidates[count:]
                            if item['collection'] != selected[0]['collection']
                            and item['kind'] in CHARACTER_KINDS)
    return [{
            "id": item["id"],
            "collection": item['collection'],
            "kind": item['kind'],
            "data_uri": _data_uri(item["path"], item["sha256"]),
            "width": item["width"],
            "height": item["height"],
        } for item in selected]


def verify_assets() -> dict:
    """Check all bundled source, sprite and license bytes without the network."""
    manifest = _manifest()
    metadata = _collection_metadata()
    _checked_bytes(metadata["license_text"])
    collection_ids = {item["id"] for item in metadata["collections"]}
    if collection_ids != {'monster-builder', 'jumper-pack', 'planets', 'splat-pack'}:
        raise ValueError("The space-art bank needs the four requested collections")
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
        if item.get('animal') is not False or any(word in item['id']
                                                for word in ('rabbit', 'bunny', 'animal-')):
            raise ValueError(f"An animal cannot enter the space-art bank: {item['id']}")
        if item.get('kind') not in {'alien', 'visitor', 'planet', 'slime', 'cloud'}:
            raise ValueError(f"Unknown space-art kind: {item['id']}")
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
        "kinds": dict(Counter(item['kind'] for item in manifest['creatures'])),
        "all_original_planets": sum(item['id'].startswith('planet-original-')
                                    for item in manifest['creatures']),
        "animals": 0,
        "original_bytes": sum((ART_ROOT/item['path']).stat().st_size
                              for item in manifest['sources']),
        "sprite_bytes": sum((ART_ROOT / item["path"]).stat().st_size
                            for item in manifest["creatures"]),
        "mean_data_uri_bytes": round(sum(encoded_sizes) / len(encoded_sizes), 1),
        "max_data_uri_bytes": max(encoded_sizes),
    }


def rebuild_assets() -> dict:
    """Rebuild the small PNGs from bundled originals and manifest recipes.

    This optional authoring operation uses Pillow.  It performs only cropping,
    resizing, palette reduction and placement of the original artwork;
    composition, optional colour tint and rotation are recorded in the recipe.
    It fetches no remote resources and introduces no generated imitation art.
    """
    from PIL import Image, ImageOps, __version__ as pillow_version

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
                if layer.get('tint'):
                    alpha = part.getchannel('A')
                    color = layer['tint']
                    if layer.get('tint_mode') == 'flat':
                        part = Image.new('RGBA', part.size, color)
                    else:
                        rgb = tuple(int(color[index:index+2], 16) for index in (1,3,5))
                        dark = tuple(round(value*.28) for value in rgb)
                        part = ImageOps.colorize(ImageOps.grayscale(part), dark, rgb).convert('RGBA')
                    part.putalpha(alpha)
                if layer.get("mirror", False):
                    part = part.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                if layer.get('size'):
                    part = part.resize(tuple(layer['size']), Image.Resampling.LANCZOS)
                scale = layer.get("scale", 1)
                if scale != 1:
                    part = part.resize((max(1, round(part.width * scale)),
                                        max(1, round(part.height * scale))),
                                       Image.Resampling.LANCZOS)
                if layer.get('rotate'):
                    part = part.rotate(layer['rotate'], resample=Image.Resampling.BICUBIC,
                                       expand=True)
                if layer.get('opacity') is not None:
                    opacity = layer['opacity']
                    part.putalpha(part.getchannel('A').point(lambda value: round(value*opacity)))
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
    _selection_deck.cache_clear()
    _selection_stride.cache_clear()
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
