#!/usr/bin/env python3
"""Prepare ONE release manifest from successful GitHub Actions runs on main.

Run locally with gh. Pass commit SHAs or numeric run IDs. By default print the
verified JSON. --write replaces only the requested local file, without a push.
For kit-publication pass both the release-kits and arm-kits runs.
For kit-inputs or platform-publication, --freedos VERSION or --nt4 VERSION
updates the four ZIPs of one platform, keeping all other approvals and previews.
"""
import argparse
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from verify_platform_run import verify
from embedded.publish import PORTS, REPO, api, metadata
from platforms.catalog import ARM64_SUFFIX, desktop_files, linux_arm64
from release_packages import (FREEDOS_SUFFIX, NT4_COMPACT_SUFFIX, NT4_FULL_SUFFIX, NT4_SUFFIXES,
                              edition_version, freedos_version, nt4_editions, nt4_version)

PRODUCERS = {
    "android-publication": {"android-release"},
    "compact-inputs": {"platforms", "embedded-desktop", "embedded-cross"},
    "terminal-inputs": {"compact-clients"},
    "kit-inputs": {"compact-clients", "terminal-desktop", "terminal-cross", "android-release",
                   "embedded-cross", "platforms", *(workflow for workflow, _ in PORTS.values())},
    "platform-publication": {"release-kits"},
    "kit-publication": {"release-kits", "arm-kits"},
}
TARGETS = ["windows-x64", "macos-arm64", "macos-x86_64"]
X86_PRODUCERS = {"kit-inputs": "platforms", "platform-publication": "release-kits"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def origin(stage, name):
    if stage == "kit-publication":
        return {"arm-kits"} if name.endswith(ARM64_SUFFIX) else {"release-kits"}
    if stage != "kit-inputs":
        return PRODUCERS[stage]
    if name.endswith(("-freedos-x86.zip", "-windows-nt4-x86.zip")):
        return {"platforms"}
    if name.endswith("-android.zip"):
        return {"embedded-cross"}
    if "-android-" in name:
        return {"android-release" if name.startswith("LMX-Compact-") else "terminal-cross"}
    if name.startswith("LMX-Terminal-") and not name.endswith("-linux-x86_64.zip"):
        return {"terminal-cross" if "riscv64" in name else "terminal-desktop"}
    return {"compact-clients"}


def indexed(stage, refs, *, freedos=None, nt4=None):
    selective = freedos is not None or nt4 is not None
    runs = set()
    for ref in refs:
        if re.fullmatch("[0-9a-f]{40}", ref):
            result = metadata(f"actions/runs?head_sha={ref}&event=push&per_page=100")
            require(result["total_count"] <= 100, "Specify individual run IDs")
            runs.update(row["id"] for row in result["workflow_runs"])
        else:
            require(ref.isdecimal(), "Expected a full commit SHA or a numeric run ID")
            runs.add(int(ref))
    for rid in sorted(runs):
        run = metadata(f"actions/runs/{rid}")
        workflow = Path(run["path"]).stem
        if workflow not in PRODUCERS[stage] or (selective and workflow != X86_PRODUCERS[stage]):
            continue
        require(run["path"] == f".github/workflows/{workflow}.yml" and
                run["repository"]["full_name"] == run["head_repository"]["full_name"] == REPO and
                run["head_branch"] == "main" and run["event"] in ("push", "workflow_dispatch"),
                f"Unexpected build {rid}")
        for folder in ("src", "seed/linux"):
            trees = subprocess.check_output(["git", "rev-parse", "HEAD:" + folder,
                                             run["head_sha"] + ":" + folder], cwd=ROOT).splitlines()
            require(trees[0] == trees[1], f"Stale {folder} in run {rid}")
        jobs = metadata(f"actions/runs/{rid}/jobs?per_page=100")["jobs"]
        for item in metadata(f"actions/runs/{rid}/artifacts?per_page=100")["artifacts"]:
            if not item["expired"] and item["workflow_run"]["id"] == rid:
                yield workflow, run, jobs, item


def digest(data):
    return hashlib.sha256(data).hexdigest()


def download(item):
    raw = api(f"actions/artifacts/{item['id']}/zip")
    require("sha256:" + digest(raw) == item["digest"], item["name"])
    return zipfile.ZipFile(io.BytesIO(raw))


def nt4_inputs(version):
    # platforms creates plain ZIPs. release-kits adds -full198 only to Full.
    return {name.replace(NT4_FULL_SUFFIX, NT4_COMPACT_SUFFIX): role
            for name, role in nt4_editions(version).items()}


def x86_request(stage, template, freedos, nt4):
    require(freedos is None or nt4 is None, "Choose either --freedos or --nt4")
    if nt4 is not None:
        version, target, option = nt4, "windows-nt4-x86", "--nt4"
        suffixes = NT4_SUFFIXES
    else:
        version, target, option = freedos, "freedos-x86", "--freedos"
        suffixes = (FREEDOS_SUFFIX,)
    require(stage in X86_PRODUCERS, f"Use {option} with kit-inputs or platform-publication")
    require(re.fullmatch(r"[1-9][0-9]*-r(?:0|[1-9][0-9]*)", version), f"Invalid {option} version")
    doc = json.loads(template)
    packages = doc["packages"] if stage == "kit-inputs" else doc
    if nt4 is None:
        previous = freedos_version(packages)
    elif stage == "kit-inputs":
        previous = edition_version(packages, NT4_SUFFIXES, nt4_inputs, "NT4")
    else:
        previous = nt4_version(packages)
    require(tuple(map(int, version.split("-r"))) >= tuple(map(int, previous.split("-r"))),
            f"Refusing to roll back {target}")
    renamed = {name.replace(previous, version, 1) if name.endswith(suffixes) else name: pin
               for name, pin in packages.items()}
    if stage == "kit-inputs":
        doc["packages"] = renamed
        doc["build"] = [target]
        if nt4 is not None:
            doc.pop("ntFullOnly", None)
        return doc, suffixes
    return renamed, suffixes


def collect(stage, version, template, artifacts, *, freedos=None, nt4=None):
    if freedos is not None or nt4 is not None:
        doc, suffixes = x86_request(stage, template, freedos, nt4)
    else:
        suffixes = ()
        sdk = version.replace("-r", "-abi1-r")
        doc = json.loads(re.sub(r"\b\d+-(abi1-)?r\d+\b", lambda m: sdk if m[1] else version, template))
    if stage == "terminal-inputs":
        doc["build"] = TARGETS
    if stage == "kit-publication":
        # Native ARM builds already produce final kits, including the ABI SDK.
        # A pre-ARM template must not silently omit any of the five artifacts.
        for name in sorted(desktop_files(linux_arm64(version))):
            doc.setdefault(name, None)
    if stage == "kit-inputs" and not suffixes:
        doc.pop("ntFullOnly", None)
        doc["ports"] = {}
        doc["build"] = TARGETS + ["linux-x86_64", "linux-riscv64-musl", "android-arm64",
                                  "android-x86_64", "freedos-x86", "windows-nt4-x86", "wasm-wasi-node"]
    groups = [doc["packages"], doc.get("full", {})] if "packages" in doc else [doc]
    if stage == "android-publication":
        groups, doc = [], None
    needed = {name: group for group in groups for name in group if not suffixes or name.endswith(suffixes)}
    found = set()
    for workflow, run, jobs, item in artifacts:
        rid, sha = run["id"], run["head_sha"]
        if stage == "android-publication" and item["name"] == f"LMX-{version}-android-signed":
            require(doc is None and run["conclusion"] == "success", f"Ambiguous or failed Android build {rid}")
            with download(item) as z:
                doc = json.loads(z.read("android-publication.json"))
                names = [f"LMX-{edition}{version}-android.apk" for edition in ("", "Compact-")]
                require(doc == {"version": version, "run": rid,
                                "sha256": {n: digest(z.read(n)) for n in names}}, "APK mismatch")
        if stage == "kit-inputs" and not suffixes:
            for port, (producer, pattern) in PORTS.items():
                if workflow == producer and item["name"] == pattern.format(version=version, sha=sha):
                    require(run["event"] == "push" and run["conclusion"] == "success" and
                            port not in doc["ports"] and re.fullmatch("sha256:[0-9a-f]{64}", item["digest"]), port)
                    doc["ports"][port] = dict(commit=sha, run=rid, artifact=item["id"], input=item["digest"][7:])
        name = item["name"] + ".zip"
        if name not in needed or workflow not in origin(stage, name):
            continue
        require(name not in found, f"Two builds of {name}, select one by run ID")
        verify(run, jobs, name, REPO)
        with download(item) as z:
            require(z.namelist().count(name) == 1, name)
            needed[name][name] = dict(run=rid, sha256=digest(z.read(name)))
        found.add(name)
    require(doc is not None, "Missing signed APK pair")
    require(found == needed.keys(), f"Missing {sorted(needed.keys() - found)}")
    if stage == "kit-inputs" and not suffixes:
        require(doc["ports"].keys() == PORTS.keys(), f"Missing {sorted(PORTS.keys() - doc['ports'].keys())}")
    return doc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=PRODUCERS)
    parser.add_argument("refs", nargs="+")
    subset = parser.add_mutually_exclusive_group()
    subset.add_argument("--freedos", metavar="VERSION", help="update only the four FreeDOS packages")
    subset.add_argument("--nt4", metavar="VERSION", help="update only the four Windows NT x86 packages")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    selection = dict(freedos=args.freedos, nt4=args.nt4)
    if any(v is not None for v in selection.values()) and args.stage not in X86_PRODUCERS:
        parser.error("--freedos and --nt4 require kit-inputs or platform-publication")
    path = ROOT / ".github" / (args.stage + ".json")
    version, = re.findall(r"^default_version=(\d+-r\d+)$", Path(__file__).with_name("packages.sh").read_text(), re.M)
    with redirect_stdout(sys.stderr):
        data = collect(args.stage, version, path.read_text(),
                       indexed(args.stage, args.refs, **selection), **selection)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.write:
        path.write_text(text)
        print(path)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
