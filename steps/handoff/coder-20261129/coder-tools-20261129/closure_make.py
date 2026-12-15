# The two manifests of an lmx-dev closure (tools/lmx_dev/README.md, "Registered producer closures") and the closure
# block for the configuration. Working tool of coder (2026-11-27); the lead puts the block into config.json by hand.
#   python -I closure_make.py OUT_DIR STAGE_DIR ACCEPTED_REVISION REPO PATH producer...
# stage.sha256: every file under STAGE_DIR/src, <sha256>  src/<relative path>, paths relative to the stage.
# artifacts.sha256: the producers, <sha256>  <absolute path>.
import hashlib
import io
import json
import os
import sys


def sha(path):
    with open(path, "rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def main():
    out, stage, revision, repo = sys.argv[1:5]
    producers = sys.argv[5:]
    os.makedirs(out, exist_ok=True)
    rows = []
    base = os.path.join(stage, "src")
    for folder, dirs, files in os.walk(base):
        for name in files:
            full = os.path.join(folder, name)
            rel = os.path.relpath(full, stage).replace(os.sep, "/")
            rows.append((rel, sha(full)))
    rows.sort()
    stage_manifest = os.path.join(out, "stage.sha256")
    with io.open(stage_manifest, "w", encoding="ascii", newline="\n") as f:
        for rel, digest in rows:
            f.write("%s  %s\n" % (digest, rel))
    artifacts = os.path.join(out, "artifacts.sha256")
    art = []
    for producer in producers:
        path = os.path.abspath(producer).replace(os.sep, "/")
        art.append((path, sha(path)))
    art.sort()
    with io.open(artifacts, "w", encoding="ascii", newline="\n") as f:
        for path, digest in art:
            f.write("%s  %s\n" % (digest, path))
    stage_sha = sha(stage_manifest)
    art_sha = sha(artifacts)
    variables = {}
    for path, digest in art:
        name = os.path.basename(path)
        if name == "graph_trans-prod.exe":
            variables["graph"] = path
        if name == "l2trans.exe":
            variables["fe"] = path
        if name == "lmxtool-tool.exe":
            variables["tool"] = path
        if name == "driver.o":
            variables["runtime"] = path
    block = {
        "role": "accepted",
        "description": "Base set accepted for plan v3 stage 1 on 2026-11-27: the stage of the address/array TypeRef work "
                       "(Graph pointer02, tool05, runtime12) with the hosted frontend sol-k4-feh01 of sol-k4-build-17. "
                       "Receipts of that set: pointer02-parser PARSER-SUITE 477 cases, 0 failed; MANIFEST 1936 files, "
                       "0 failed. Phases not run on this closure are not claimed.",
        "acceptedRevision": revision,
        "variables": variables,
        "stage": os.path.abspath(stage).replace(os.sep, "/"),
        "stageManifest": os.path.abspath(stage_manifest).replace(os.sep, "/"),
        "pinsManifest": os.path.abspath(artifacts).replace(os.sep, "/"),
        "pins": {
            os.path.abspath(stage_manifest).replace(os.sep, "/"): stage_sha,
            os.path.abspath(artifacts).replace(os.sep, "/"): art_sha,
        },
    }
    with io.open(os.path.join(out, "closure.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(block, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("stage files:", len(rows), "| stage.sha256", stage_sha)
    print("producers:", len(art), "| artifacts.sha256", art_sha)
    for path, digest in art:
        print("  %s  %s" % (digest[:16], path))


if __name__ == "__main__":
    main()
