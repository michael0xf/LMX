# The lmx-dev closure of the generator slice's candidate coder-gen05: two manifests (stage.sha256 over every file
# under STAGE/src, artifacts.sha256 over the producers), the closure block, and its entry in the service
# configuration (the lead registers it). Working tool of coder (2026-11-27).
#   python -I closure_gen05.py OUT_DIR STAGE_DIR REVISION NAME DESCRIPTION_FILE producer...
import hashlib
import io
import json
import os
import sys

CONFIG = "C:/Nyasha_Planet/LMX/build2/lmx_dev/config.json"


def sha(path):
    with open(path, "rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def plain(path):
    return os.path.abspath(path).replace(os.sep, "/")


def main():
    out, stage, revision, name, description_file = sys.argv[1:6]
    producers = sys.argv[6:]
    os.makedirs(out, exist_ok=True)
    rows = []
    for folder, _, files in os.walk(os.path.join(stage, "src")):
        for file_name in files:
            full = os.path.join(folder, file_name)
            rows.append((os.path.relpath(full, stage).replace(os.sep, "/"), sha(full)))
    rows.sort()
    stage_manifest = plain(os.path.join(out, "stage.sha256"))
    with io.open(stage_manifest, "w", encoding="ascii", newline="\n") as handle:
        for rel, digest in rows:
            handle.write("%s  %s\n" % (digest, rel))
    art = sorted((plain(path), sha(path)) for path in producers)
    pins_manifest = plain(os.path.join(out, "artifacts.sha256"))
    with io.open(pins_manifest, "w", encoding="ascii", newline="\n") as handle:
        for path, digest in art:
            handle.write("%s  %s\n" % (digest, path))
    stage_sha, art_sha = sha(stage_manifest), sha(pins_manifest)
    variables = {}
    for path, _ in art:
        base = os.path.basename(path)
        if base == "graph_trans-prod.exe":
            variables["graph"] = path
        elif base == "l2trans.exe":
            variables["fe"] = path
        elif base == "lmxtool-tool.exe":
            variables["tool"] = path
        elif base == "driver.o":
            variables["runtime"] = path
    block = {
        "role": "accepted",
        "description": io.open(description_file, encoding="utf-8").read().strip(),
        "acceptedRevision": revision,
        "variables": variables,
        "stage": plain(stage),
        "stageManifest": stage_manifest,
        "pinsManifest": pins_manifest,
        "pins": {stage_manifest: stage_sha, pins_manifest: art_sha},
    }
    with io.open(os.path.join(out, "closure.json"), "w", encoding="utf-8", newline="\n") as handle:
        json.dump(block, handle, ensure_ascii=False, indent=1)
        handle.write("\n")
    print("stage files:", len(rows), "| stage.sha256", stage_sha)
    for path, digest in art:
        print("  %s  %s" % (digest, path))
    print("artifacts.sha256", art_sha)
    if "--register" in sys.argv[0] or True:
        config = json.load(io.open(CONFIG, encoding="utf-8"))
        if name in config["closures"] and config["closures"][name] != block:
            print("closure exists with another content:", name)
            return 2
        config["closures"][name] = block
        with io.open(CONFIG, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(config, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        print("registered closure:", name, "| closures:", ", ".join(config["closures"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
