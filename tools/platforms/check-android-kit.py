"""Check source-kit files after Android asset filtering and before APK signing."""
import hashlib
import sys
from zipfile import ZipFile

flavor, apk = sys.argv[1:]
if flavor not in ("compact", "full"):
    raise SystemExit("Expected compact or full")
with ZipFile(apk) as package:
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
        if hashlib.sha256(read("core/" + path)).hexdigest() != expected:
            raise SystemExit(f"Changed source file: {path}")
        paths.add(path)
    read("core/README.md")
    required = {
        "LICENSE", "src/kernel/arena/arena.lm2", "src/kernel/tool/tool.lm2",
        "src/tool/recipe.lm2", "src/tool/tool-program.lm2",
        "lmx-dev/kernel-3/kernel/arena.lm2", "lmx-dev/kernel-3/recipe.lm2",
        "lmx-dev/kernel-3/tool-program.lm2",
    }
    if flavor == "full":
        required.update({"tools/build_from_seed.sh", "lmx-dev/libraries/install/install.lm2",
                         "docs/com.mtk.map/lmx_commander/native/window.lm2",
                         "docs/runtime_server/native/program.lm2"})
        for abi, machine in (("arm64-v8a", 183), ("x86_64", 62)):
            tool = "LMX-Tool/" + abi + "/"
            elf = read(tool + "lmx")
            if elf[:6] != b"\x7fELF\x02\x01" or int.from_bytes(elf[18:20], "little") != machine:
                raise SystemExit(f"Wrong Tool architecture: {abi}")
            for item in ("lmx.c", "lmx.lmx", "lmx.build"):
                read(tool + item)
                required.add("seed/linux/" + item)
    elif any(name.startswith(("assets/LMX-Tool/", "assets/core/seed/",
                              "assets/core/lmx-dev/libraries/")) for name in package.namelist()):
        raise SystemExit("Full-only content found in Compact")
    if required - paths:
        raise SystemExit(f"Missing sources: {sorted(required - paths)}")
    print(f"{flavor}: verified {len(paths)} readable source files")
