"""Rebuild the launcher of an already verified desktop archive, leaving its programs intact."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[2]

# Use the same crypto sources, release compiler wrapper and kit_files.h as
# terminal-linux.sh and terminal-desktop.sh. All writes are in temporary staging.
_BUILD = r"""
stage=$1
here=$PWD/docs/com.mtk.map/http/network/kit
export CC=$here/release-cc.sh LMX_KIT_TARGET=$TARGET
unset LMX_APP_DIR LMX_KIT_HOME LMX_CHECK_WINDOW LMX_BUNDLED_MUSL SDL_RUNTIME
case "$TARGET" in
    linux) export LMX_KIT_CC=${MUSL_CC:-musl-gcc} LMX_KIT_NO_ATOMIC=1 ;;
    win) export LMX_KIT_CC=${WINDOWS_CC:-x86_64-w64-mingw32-gcc-posix} ;;
    mac)
        export MACOSX_DEPLOYMENT_TARGET=11.0 LMX_KIT_CC="$stage/lmx-gcc"
        cat > "$LMX_KIT_CC" <<'CC'
#!/bin/sh
exec gcc-15 -std=gnu11 -D_DARWIN_C_SOURCE -static-libgcc "$@"
CC
        chmod +x "$LMX_KIT_CC" ;;
esac
. "$here/release-gcc.sh"
require_release_gcc "$LMX_KIT_CC"
. tools/lmx_dev/packages.sh
packages_machine() { echo "$TARGET"; }
LMX_LIBRARIES=third_party/lmx_c99_compact/vendor
CFLAGS= LIBS= LMX_CSOURCES=
packages_write lmx-dev/libraries/crypto crypto "$stage/rows" || exit 2
packages_apply "$stage/rows" || exit 2
if [ "$TARGET" = linux ]; then CFLAGS="-D_GNU_SOURCE $CFLAGS"; fi
mkdir -p "$stage/client/objects"
i=0
for file in $LMX_CSOURCES; do
    i=$((i+1))
    "$CC" -std=c99 $CFLAGS -c "$file" -o "$stage/client/objects/$i.o"
done
sh "$here/finish.sh" "$stage/LMX" "$stage/client"
"""


APP = "LMX Commander.app"
RESOURCES = APP + "/Contents/Resources/"
COMPONENTS = ("check", "pair", "client", "terminal", "tree", "window")


def _signed_mac(stage: Path, arch: str) -> dict[str, bytes]:
    """Refresh only the repository's ad-hoc bundle signature and its launcher."""
    app = stage / APP
    command = app / "Contents/MacOS/LMX Commander"
    launcher = stage / "LMX/lmx"
    if subprocess.check_output(["lipo", "-archs", launcher], text=True).strip() != arch:
        raise ValueError(f"Expected a native {arch} launcher")
    signature = subprocess.check_output(["codesign", "--display", "--verbose=4", app],
                                        stderr=subprocess.STDOUT, text=True)
    if "Signature=adhoc" not in signature.splitlines():
        raise ValueError("Cannot replace a non-ad-hoc app signature")
    launcher.replace(stage / RESOURCES / "lmx")
    # Match kit/macos_launch.sh. Never re-sign the programs in Resources.
    for path in (command, app):
        subprocess.run(["codesign", "--sign", "-", "--force", "--timestamp=none", path], check=True)
    subprocess.run(["codesign", "--verify", "--strict", app], check=True)
    return {path.relative_to(stage).as_posix(): path.read_bytes() for path in (
        stage / RESOURCES / "lmx", command, app / "Contents/_CodeSignature/CodeResources")}


def launcher(src: Path) -> dict[str, bytes]:
    """Return replacement ZIP members for an existing Full desktop kit."""
    match = re.fullmatch(r"LMX-(Terminal-)?(\d+-r\d+)-(linux-x86_64|windows-x64|macos-arm64|macos-x86_64)\.zip", src.name)
    if not match:
        return {}
    terminal, version, platform = match.groups()
    mac = platform.startswith("macos-")
    if mac and terminal:  # Built directly from the current check_files.h.
        return {}
    target = "mac" if mac else "linux" if platform == "linux-x86_64" else "win"
    name = "LMX/lmx.exe" if target == "win" else "LMX/lmx"
    with tempfile.TemporaryDirectory() as tmp, ZipFile(src) as old:
        stage = Path(tmp)
        if mac:
            old.getinfo(RESOURCES + "lmx")
            prefixes = (APP + "/",)
        else:
            old.getinfo(name)
            prefixes = tuple("LMX/" + component + "/" for component in COMPONENTS)
        for item in old.infolist():
            path = item.filename
            if item.is_dir() or not path.startswith(prefixes):
                continue
            if not re.fullmatch(r"[a-zA-Z0-9_ ./-]+", path) or ".." in path.split("/"):
                raise ValueError(path)
            dest = stage / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as output:
                output.write(old.read(item))
            if item.external_attr >> 16 & 0o111:
                dest.chmod(0o755)
        if mac:
            # Keep the signed resources, guides and notices intact. finish.sh
            # generates its own temporary guides and notices outside the app.
            for component in COMPONENTS:
                shutil.copytree(stage / RESOURCES / component, stage / "LMX" / component)
        if (stage / "LMX/window").is_dir() != (terminal is None):
            raise ValueError(f"Unexpected window layout in {src.name}")
        env = dict(os.environ, TARGET=target, LMX_KIT_VERSION=version, LC_ALL="C",
                   TZ="UTC", SOURCE_DATE_EPOCH="946684800")
        subprocess.run(["sh", "-eu", "-c", _BUILD, "kit_launcher", stage],
                       cwd=ROOT, env=env, check=True)
        data = (stage / name).read_bytes()
        if f"LMX {version}".encode() not in data or (b"Terminal edition." in data) != bool(terminal):
            raise ValueError(f"Wrong launcher for {src.name}")
        if mac:
            return _signed_mac(stage, platform.removeprefix("macos-"))
        return {name: data}
