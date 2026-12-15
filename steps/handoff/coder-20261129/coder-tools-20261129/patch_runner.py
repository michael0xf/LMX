"""Apply the closure selection, admission and verification changes to the runner copy of the lmx-dev package.

    python patch_runner.py <out/tools/lmx_dev>
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "runner.py"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    rep("from .diagnostics import collect, is_hosted_p0_rejection\n",
        "from .closures import Refused, admit, listing, require, select, stage_inventory, validate, verify_pins\n"
        "from .diagnostics import collect, is_hosted_p0_rejection\n")
    rep(r'''            "diagnosticCount", "unparsedDiagnosticLines", "diagnosticsOmitted")''' + "\n",
        r'''            "diagnosticCount", "unparsedDiagnosticLines", "diagnosticsOmitted", "closure")''' + "\n")
    rep(r'''        if data.get("version") != 1:
            raise ValueError("Unsupported configuration version")
''', r'''        if data.get("version") != 1:
            raise ValueError("Unsupported configuration version")
        validate(data)
''')
    rep(r'''    def gate(self, config: dict) -> None:
        path = Path(config["permit"])
        if not path.exists():
            raise Unavailable("Compiler window is closed. The lead must grant a permit from CLI after freeing the pipeline.")
        permit = json.loads(path.read_text(encoding="utf-8"))
        if (permit.get("configHash") != config["_loadedHash"] or sha(self.config) != config["_loadedHash"]
                or permit.get("expires", 0) <= time.time()):
            raise Unavailable("Compiler permit expired or belongs to a different producer configuration.")
''', r'''    def permit(self, config: dict) -> dict:
        path = Path(config["permit"])
        if not path.exists():
            raise Unavailable("Compiler window is closed. The lead must grant a permit from CLI after freeing the pipeline.")
        return json.loads(path.read_text(encoding="utf-8"))

    def gate(self, config: dict, effective: dict | None = None) -> None:
        """The window is open for this configuration; with a selected closure, its name and content are admitted."""
        permit = self.permit(config)
        if (permit.get("configHash") != config["_loadedHash"] or sha(self.config) != config["_loadedHash"]
                or permit.get("expires", 0) <= time.time()):
            raise Unavailable("Compiler permit expired or belongs to a different producer configuration.")
        if effective is not None:
            try:
                admit(permit, effective)
            except Refused as error:
                raise Unavailable(str(error)) from None
''')
    rep(r'''        lock = config.get("lock")
        return {"compilerWindow": "permitted" if ready else "closed", "reason": reason,
''', r'''        try:
            permit = self.permit(config) if config else None
        except (OSError, ValueError, KeyError, Unavailable):
            permit = None
        lock = config.get("lock")
        return {"compilerWindow": "permitted" if ready else "closed", "reason": reason,
''')
    rep(r'''                                      "reason": op.get("unavailable")}
                               for name, op in config.get("operations", {}).items()}}
''', r'''                                      "reason": op.get("unavailable")}
                               for name, op in config.get("operations", {}).items()},
                # admitted: the permit names the closure and its registered content; the window is compilerWindow.
                "closures": listing(config, permit)}
''')
    rep(r'''    def run(self, operation: str, file: str | None = None, cancel: Event | None = None) -> dict:
''', r'''    def run(self, operation: str, file: str | None = None, cancel: Event | None = None, closure: str = "") -> dict:
''')
    rep(r'''                if source.suffix.lower() not in op.get("suffixes", [".lm2", ".lm3"]):
                    raise ValueError("This accepted producer does not support that file extension")
            self.gate(config)
            with machine_lock(Path(config["lock"]), [Path(p) for p in config.get("busy_markers", [])]):
                self.gate(config)
''', r'''                if source.suffix.lower() not in op.get("suffixes", [".lm2", ".lm3"]):
                    raise ValueError("This accepted producer does not support that file extension")
            # Which bundle answers: a registered name, or the accepted default. Both are refused before anything starts.
            try:
                effective = select(config, closure)
                require(operation, effective)
            except Refused as error:
                raise Unavailable(str(error)) from None
            result["closure"] = {"name": effective["closureName"], "role": effective["closureRole"],
                                 "selection": "explicit" if closure else "default",
                                 "effectiveHash": effective["effectiveHash"],
                                 "acceptedRevision": effective.get("acceptedRevision")}
            self.gate(config, effective)
            with machine_lock(Path(config["lock"]), [Path(p) for p in config.get("busy_markers", [])]):
                self.gate(config, effective)
''')
    rep(r'''                for path, expected in config.get("pins", {}).items():
                    if not Path(path).is_file() or sha(Path(path)) != expected:
                        raise Unavailable(f"Accepted producer/dependency changed: {path}")
''', r'''                # The integrity of the selected bundle is proved here, under the shared lock, before any process.
                try:
                    result["closure"]["pinsVerified"] = verify_pins(effective)
                    inventory, stage_files = stage_inventory(effective)
                except Refused as error:
                    result["closure"]["stage"] = error.inventory
                    raise Unavailable(str(error)) from None
                result["closure"]["stage"] = inventory
''')
    rep(r'''                paths = [self.config, *[Path(p) for p in config.get("watch", [])],
                         *[Path(p) for p in config.get("pins", {})]]
''', r'''                paths = [self.config, *[Path(p) for p in config.get("watch", [])],
                         *[Path(p) for p in effective.get("pins", {})], *stage_files]
''')
    rep(r'''                variables = dict(config.get("variables", {}), repo=str(self.root), run=str(run_dir),
                                 source=str(source or ""), stage=str(config.get("stage", "")))
                if op.get("copy_stage"):
                    stage = run_dir / "stage"
                    shutil.copytree(config["stage"], stage)
                    variables["stage"] = str(stage)
                    for src, relative in config.get("stage_files", {}).items():
''', r'''                variables = dict(effective.get("variables", {}), repo=str(self.root), run=str(run_dir),
                                 source=str(source or ""), stage=str(effective.get("stage", "")))
                if op.get("copy_stage"):
                    stage = run_dir / "stage"
                    shutil.copytree(effective["stage"], stage)
                    variables["stage"] = str(stage)
                    for src, relative in effective.get("stage_files", {}).items():
''')
    rep(r'''                write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
                self.gate(config)
''', r'''                write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
                self.gate(config, effective)
''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("runner.py updated")


if __name__ == "__main__":
    main()
