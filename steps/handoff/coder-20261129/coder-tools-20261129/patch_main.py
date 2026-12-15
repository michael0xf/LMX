"""Apply the closure CLI and permit changes to the __main__ copy of the lmx-dev package.

    python patch_main.py <out/tools/lmx_dev>
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "__main__.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    rep(r'''from .runner import Runner, public_result, sha, write_json
from .spec import SpecIndex


def main() -> int:
''', r'''from .closures import DEFAULT_CLOSURE, select
from .runner import Runner, public_result, sha, write_json
from .spec import SpecIndex


def grant(runner: Runner, seconds: int, reason: str, closures: list[str]) -> dict:
    """Lead only, CLI only: the window is never opened by MCP.

    The permit names the closures it admits and, for each registered one, the hash of its effective configuration.
    Without names it admits the accepted bundle only and keeps the former shape.
    """
    data = runner.load()
    if Path(data["lock"]).exists() or any(Path(p).exists() for p in data.get("busy_markers", [])):
        raise ValueError("The shared pipeline is busy")
    admitted, hashes = [DEFAULT_CLOSURE], {}
    for name in dict.fromkeys(closures):
        effective = select(data, name)
        if name != DEFAULT_CLOSURE:
            hashes[name] = effective["effectiveHash"]
    permit = {"expires": time.time() + seconds, "configHash": sha(runner.config), "reason": reason}
    if closures:
        permit.update(closures=admitted, effectiveHashes=hashes)
    write_json(Path(data["permit"]), permit)
    return permit


def main() -> int:
''')
    rep(r'''    check.add_argument("--phase", choices=["syntax", "static", "translate"], default="syntax")
''', r'''    check.add_argument("--phase", choices=["syntax", "static", "translate"], default="syntax")
    check.add_argument("--closure", default="",
                       help="Registered producer closure for syntax/translate (name only); default: the accepted bundle")
''')
    rep(r'''    permit.add_argument("--reason", required=True)
''', r'''    permit.add_argument("--reason", required=True)
    permit.add_argument("--closure", action="append", default=[],
                        help="Also admit this registered closure by name (repeatable); the accepted bundle is always admitted")
''')
    rep(r'''            data = runner.load()
            if Path(data["lock"]).exists() or any(Path(p).exists() for p in data.get("busy_markers", [])):
                raise ValueError("The shared pipeline is busy")
            result = {"expires": time.time() + args.seconds, "configHash": sha(config), "reason": args.reason}
            write_json(Path(data["permit"]), result)
''', r'''            result = grant(runner, args.seconds, args.reason, args.closure)
''')
    rep(r'''            result = runner.run("check:" + args.phase, args.file) if args.command == "check" else runner.run("bootstrap:" + args.profile)
''', r'''            result = (runner.run("check:" + args.phase, args.file, closure=args.closure) if args.command == "check"
                      else runner.run("bootstrap:" + args.profile))
''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("__main__.py updated")


if __name__ == "__main__":
    main()
