"""Fetch the library objects produced for the requested target on main."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def digest(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
        return h.hexdigest()


def run(*args):
    subprocess.run(args, check=True)


def fetch_code(sources, dest):
    repo = os.environ["GITHUB_REPOSITORY"]
    for item in sources:
        run_id = int(item["run"])
        meta = json.loads(subprocess.check_output(["gh", "api", f"repos/{repo}/actions/runs/{run_id}"]))
        if (meta["head_repository"]["id"] != meta["repository"]["id"] or
                meta["repository"]["full_name"] != repo or meta["head_branch"] != "main" or
                meta["event"] not in ("push", "workflow_dispatch") or
                meta["path"] != ".github/workflows/full-inventory.yml" or meta["head_sha"] != item["commit"]):
            raise ValueError("Unexpected library producer")
        listing = json.loads(subprocess.check_output([
            "gh", "api", f"repos/{repo}/actions/runs/{run_id}/artifacts?per_page=100"]))
        artifacts = {a["name"] for a in listing["artifacts"] if not a["expired"]}
        for target in item["targets"]:
            if not re.fullmatch("[a-z0-9_-]+", target):
                raise ValueError(target)
            folder = dest / target
            folder.mkdir()
            run("gh", "run", "download", str(run_id), "-n", "code-" + target, "-D", folder)
            manifest = json.loads((folder/"contents.json").read_text())
            if manifest["target"] != target or set(manifest["files"]) != {p.name for p in folder.iterdir()} - {"contents.json"}:
                raise ValueError(f"Inconsistent archive transfer for {target}")
            # Older Win64 producers shipped the MinGW runtimes only with
            # the tested L2 client. Match its DLL before reusing them.
            if (target == "windows-x64" and (folder/"lmx_full.dll").is_file()
                    and "diagnostic-win-client" in artifacts):
                with tempfile.TemporaryDirectory() as tmp:
                    tested = Path(tmp)
                    run("gh", "run", "download", str(run_id), "-n", "diagnostic-win-client", "-D", tested)
                    if digest(tested/"lmx_full.dll") != digest(folder/"lmx_full.dll"):
                        raise ValueError("Windows client used a different Full DLL")
                    for runtime in tested.glob("*.dll"):
                        destination = folder / runtime.name
                        if destination.exists():
                            if digest(runtime) != digest(destination):
                                raise ValueError(f"Conflicting Win64 runtime {runtime.name}")
                        else:
                            shutil.copy2(runtime, destination)
            manifest["files"] = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")
                                       if p.is_file() and p != folder/"contents.json")
            (folder/"contents.json").write_text(json.dumps(manifest, indent=2) + "\n")
            print(target, len(manifest["present"]), "built", manifest["missing"], flush=True)


def deliver(folder, target):
    """Materialize the actual link inputs and images next to the native ABI."""
    request = json.loads(Path(".github/library-inputs.json").read_text())
    producer, = [item for item in request["sources"] if target in item["targets"]]
    output = folder / "abi/full"
    with tempfile.TemporaryDirectory() as tmp:
        fetch_code([dict(producer, targets=[target])], Path(tmp))
        shutil.copytree(Path(tmp)/target, output)
    return output
