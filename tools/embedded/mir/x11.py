"""Stage the X11 clients used through dlopen by Commander and SDL3."""

from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile


# The client SONAMEs and their Debian/Ubuntu copyright notices. Always keep
# the XCB subset for the task switcher, even in the terminal edition.
XCB = {
    "libxcb.so.1": "libxcb1",
    "libXau.so.6": "libxau6",
    "libXdmcp.so.6": "libxdmcp6",
}
WINDOW = {
    "libX11.so.6": "libx11-6",
    "libX11-xcb.so.1": "libx11-xcb1",
    "libXcursor.so.1": "libxcursor1",
    "libXext.so.6": "libxext6",
    "libXfixes.so.3": "libxfixes3",
    "libXi.so.6": "libxi6",
    "libXrandr.so.2": "libxrandr2",
    "libXrender.so.1": "libxrender1",
    "libXss.so.1": "libxss1",
    "libXtst.so.6": "libxtst6",
    "libxkbcommon.so.0": "libxkbcommon0",
}


def probe(folder, names):
    # Use the actual JIT and glibc search rules, without setting any loader
    # paths. Loading just a SONAME must find our copy even on a full desktop.
    env = dict(os.environ, LD_DEBUG="libs")
    env.pop("LD_DEBUG_OUTPUT", None)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "probe.c"
        src.write_text("""
extern void *dlopen(const char *, int);
int main(int argc, char **argv) {
    for (int i = 1; i < argc; ++i)
        if (!dlopen(argv[i], 2 /* RTLD_NOW */)) return i;
    return 0;
}
""", encoding="ascii")
        result = subprocess.run([folder / "c2m", "-w", src, "-eg", *names],
                                cwd=tmp, env=env, stderr=subprocess.PIPE, text=True)
    loaded = {line.split("calling init: ", 1)[1].strip()
              for line in result.stderr.splitlines() if "calling init: " in line}
    missing = [name for name in names if str(folder / name) not in loaded]
    if result.returncode or missing:
        raise RuntimeError(f"Could not load local libraries {missing}\n{result.stderr}")
    print(f"PASS MIR {folder.name} dlopen from package:", *names)


def stage(dest):
    lib = Path("/usr/lib/x86_64-linux-gnu")
    clients = dict(XCB)
    # Xdmcp on Ubuntu uses libbsd and libmd. Other distributions build it
    # without these libraries, in which case nothing extra is copied.
    deps = subprocess.check_output(["ldd", lib / "libxcb.so.1"], text=True)
    for name, pkg in (("libbsd.so.0", "libbsd0"), ("libmd.so.0", "libmd0")):
        if name in deps.split():
            clients[name] = pkg
    for folder in (dest / "terminal", dest / "window"):
        if not folder.is_dir():
            continue
        if folder.name == "window" and os.getenv("NC_SDL_HEADLESS") != "1":
            clients.update(WINDOW)
        for name, pkg in clients.items():
            shutil.copyfile(lib / name, folder / name)
            shutil.copyfile(Path("/usr/share/doc") / pkg / "copyright",
                            dest / "licenses" / f"{pkg}.txt")
        probe(folder, clients)


if __name__ == "__main__":
    stage(Path(sys.argv[1]).resolve())
