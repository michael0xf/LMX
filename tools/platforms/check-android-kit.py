"""Check source-kit files after Android asset filtering and before APK signing."""
import hashlib
import json
import runpy
import sys
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'full'))
from verify import verify

flavor, apk = sys.argv[1:]
if flavor not in ("compact", "full"):
    raise SystemExit("Expected compact or full")
if flavor == "full":
    verify(Path(apk))
with ZipFile(apk) as package:
    if flavor == "compact" and any(n.startswith("assets/full/") or n.endswith("/liblmx_full.so")
                                   for n in package.namelist()):
        raise SystemExit("Unexpected Full code in Compact")
    def read(path):
        blob = package.read("assets/" + path)
        if not blob:
            raise SystemExit(f"Empty asset: {path}")
        return blob

    manifest = read("core/FILES.TSV").decode("utf-8").splitlines()
    if manifest[0] != "SHA256\tfile":
        raise SystemExit("Unexpected source-kit manifest")
    paths = set()
    for row in manifest[1:]:
        expected, path = row.split("\t")
        # Compare the original bytes, including any empty source files.
        if hashlib.sha256(package.read("assets/core/" + path)).hexdigest() != expected:
            raise SystemExit(f"Changed source file: {path}")
        paths.add(path)
    export = runpy.run_path(str(Path(__file__).with_name("lmx-sources.py")))
    export["verify_src"](package, "assets/core/")
    read("core/README.md")
    required = {
        "LICENSE", "src/kernel/arena/arena.lm2", "src/kernel/tool/tool.lm2",
        "src/tool/recipe.lm2", "src/tool/tool-program.lm2",
    }
    required.update({"lmx-dev/libraries/install/install.lm2",
                     "lmx-dev/libraries/install/compact/sdk.lm2",
                     "lmx-dev/libraries/api/table.lm2", "lmx-dev/libraries/crypto/crypto.lm2"})
    if flavor == "full":
        required.update({"docs/com.mtk.map/lmx_commander/native/window.lm2",
                         "docs/com.mtk.map/lmx_commander/example.lmx",
                         "lmx-dev/libraries/db/clients/check.lm2", "docs/runtime_server/native/program.lm2"})
        read("lmx.lmx")
    bundled = {name.removeprefix("assets/core/") for name in package.namelist()
               if name.startswith("assets/core/") and not name.endswith("/")}
    if bundled != paths | {"README.md", "FILES.TSV", "LICENSE"}:
        raise SystemExit(f"{flavor} APK source tree differs from its manifest")
    for abi, machine in (("arm64-v8a", 183), ("x86_64", 62)):
        tool = "LMX-Tool/" + abi + "/"
        elf = read(tool + "lmx")
        if elf[:6] != b"\x7fELF\x02\x01" or int.from_bytes(elf[18:20], "little") != machine:
            raise SystemExit(f"Wrong Tool architecture: {abi}")
        for item in ("lmx.lmx", "lmx.build", "check.lmx", "rebuild", "rebuild.lmx"):
            read(tool + item)
        graph = read(f"loader/{abi}/lmx.lmx")
        if graph not in package.read(f"lib/{abi}/liblmx.so"):
            raise SystemExit(f"Loader graph and native image differ: {abi}")
        if flavor == "full":
            image = package.read(f"lib/{abi}/liblmx_full.so")
            report = json.loads(read(f"full/{abi}/inventory.json"))
            if hashlib.sha256(image).hexdigest() != report["sha256"]:
                raise SystemExit(f"Changed Full library: {abi}")
            print(f"{abi}: {report['built']}/{report['expected']} libraries")
    if required - paths:
        raise SystemExit(f"Missing sources: {sorted(required - paths)}")
    print(f"{flavor}: verified {len(paths)} readable source files")
