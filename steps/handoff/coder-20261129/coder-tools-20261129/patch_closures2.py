"""Keep the spelling of a manifest line for the pins and the stage files; list links by their path; uniform status items."""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "closures.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    rep(r'''def merge(pins: dict, entries: dict, origin: str) -> dict:
    """Inline pins and the lines of a manifest: one file has one hash, or the closure is refused."""
    merged = {key(path): (path, expected) for path, expected in pins.items()}
    for canonical, expected in entries.items():
        if canonical in merged and merged[canonical][1] != expected:
            raise Refused(f"{origin}: {merged[canonical][0]} is listed twice with different hashes")
        merged.setdefault(canonical, (canonical, expected))
    return {path: expected for path, expected in merged.values()}
''', r'''def merge(pins: dict, entries: dict, origin: str) -> dict:
    """Inline pins and the lines of a manifest: one file has one hash, or the closure is refused."""
    merged = {key(path): (path, expected) for path, expected in pins.items()}
    for canonical, (expected, spelling) in entries.items():
        if canonical in merged and merged[canonical][1] != expected:
            raise Refused(f"{origin}: {merged[canonical][0]} is listed twice with different hashes")
        merged.setdefault(canonical, (spelling, expected))
    return {path: expected for path, expected in merged.values()}
''')
    rep(r'''    """The lines of a sha256sum file, <sha256>  <path>: absolute paths as written, relative ones under base.

    Answers the entries by canonical path and the hash of the bytes they were read from: a later check under the
    lock compares that hash with the pinned one, so the entries are bound to the file that was verified.
    """''', r'''    """The lines of a sha256sum file, <sha256>  <path>: absolute paths as written, relative ones under base.

    Answers the entries by canonical path -- the hash and the path as the line spells it --, and the hash of the
    bytes they were read from: a later check under the lock compares that hash with the pinned one, so the entries
    are bound to the file that was verified.
    """''')
    rep(r'''        target = Path(match[2])
        canonical = key(target if target.is_absolute() else base / target)
        if canonical in entries and entries[canonical] != match[1].lower():
            raise Refused(f"{path}:{number}: {match[2]} is listed twice with different hashes")
        entries[canonical] = match[1].lower()
    return entries, hashlib.sha256(data).hexdigest()''', r'''        target = Path(match[2])
        spelling = str(target if target.is_absolute() else base / target)
        canonical = key(spelling)
        if canonical in entries and entries[canonical][0] != match[1].lower():
            raise Refused(f"{path}:{number}: {match[2]} is listed twice with different hashes")
        entries[canonical] = (match[1].lower(), spelling)
    return entries, hashlib.sha256(data).hexdigest()''')
    rep(r'''def files_under(folder: Path, chosen: str) -> set[str]:
    """The files of a tree by canonical path. A link or a junction in it is a refusal, not a hidden subtree."""
    found = set()
    for base, dirs, files in os.walk(folder):
        for name in list(dirs) + files:
            path = Path(base) / name
            if path.is_symlink() or getattr(path, "is_junction", bool)():
                raise Refused(f"Closure {chosen!r}: stage/src contains a link: {path}")
        found.update(key(Path(base) / name) for name in files)
    return found''', r'''def files_under(folder: Path, chosen: str) -> dict:
    """The files of a tree by canonical path. A link or a junction in it is a refusal, not a hidden subtree."""
    found = {}
    for base, dirs, files in os.walk(folder):
        for name in list(dirs) + files:
            path = Path(base) / name
            if path.is_symlink() or getattr(path, "is_junction", bool)():
                raise Refused(f"Closure {chosen!r}: stage/src contains a link: {path}")
        for name in files:
            found[key(Path(base) / name)] = Path(base) / name
    return found''')
    rep(r'''    present = files_under(stage / "src", chosen) if (stage / "src").is_dir() else set()
    listed = set(expected)
    added = sorted(present - listed)
    missing = sorted(listed - present)
    changed = sorted(p for p in listed if p in present and sha(Path(p)) != expected[p])
    inventory = {"root": str(stage), "manifest": str(manifest), "manifestSha256": sha(manifest), "files": len(expected),
                 "tracked": True, "added": added[:LISTED], "missing": missing[:LISTED], "changed": changed[:LISTED],
                 "addedCount": len(added), "missingCount": len(missing), "changedCount": len(changed),
                 "coverage": "The exact set of files under stage/src. Reads outside the stage are not tracked."}
    if added or missing or changed:
        kinds = [f"{len(n)} {label}" for n, label in ((added, "added"), (missing, "missing"), (changed, "changed")) if n]
        raise Refused(f"Closure {chosen!r}: stage differs from its manifest: {', '.join(kinds)} "
                      f"(added {inventory['added']}, missing {inventory['missing']}, changed {inventory['changed']})", inventory)
    return inventory, [Path(p) for p in sorted(expected)]''', r'''    present = files_under(stage / "src", chosen) if (stage / "src").is_dir() else {}
    added = sorted(str(present[p]) for p in present.keys() - expected.keys())
    missing = sorted(expected[p][1] for p in expected.keys() - present.keys())
    changed = sorted(expected[p][1] for p in expected if p in present and sha(present[p]) != expected[p][0])
    inventory = {"root": str(stage), "manifest": str(manifest), "manifestSha256": sha(manifest), "files": len(expected),
                 "tracked": True, "added": added[:LISTED], "missing": missing[:LISTED], "changed": changed[:LISTED],
                 "addedCount": len(added), "missingCount": len(missing), "changedCount": len(changed),
                 "coverage": "The exact set of files under stage/src. Reads outside the stage are not tracked."}
    if added or missing or changed:
        kinds = [f"{len(n)} {label}" for n, label in ((added, "added"), (missing, "missing"), (changed, "changed")) if n]
        raise Refused(f"Closure {chosen!r}: stage differs from its manifest: {', '.join(kinds)} "
                      f"(added {inventory['added']}, missing {inventory['missing']}, changed {inventory['changed']})", inventory)
    return inventory, [Path(expected[p][1]) for p in sorted(expected)]''')
    rep(r'''        except (Refused, Malformed, OSError, ValueError) as error:
            item = {"default": name == DEFAULT_CLOSURE, "problem": str(error)}''', r'''        except (Refused, Malformed, OSError, ValueError) as error:
            item = {"default": name == DEFAULT_CLOSURE, "admitted": False, "problem": str(error)}''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("closures.py updated")


if __name__ == "__main__":
    main()
