"""Give c2m a private C99 view of the generated source and vendor headers."""

from pathlib import Path
import re
import sys


def replace(path, dest, before, after):
    text = path.read_text(encoding="utf-8")
    if before not in text:
        raise ValueError(f"Check the MIR adapter for {path}")
    dest.write_text(text.replace(before, after), encoding="utf-8")


def prepare(source, vendor, native, inc):
    # c2m does not implement #pragma once. The miniz headers include each
    # other several times, so add a regular include guard to each one.
    for path in (vendor / "miniz").glob("*.h"):
        guard = f"LMX_MIR_{path.stem}_H"
        data = path.read_text(encoding="utf-8")
        (inc / path.name).write_text(
            f"#ifndef {guard}\n#define {guard}\n{data}\n#endif\n", encoding="utf-8")

    # The matching implementation is built once with the native audio editor.
    replace(native / "port_apps.h", inc / "port_apps.h",
            "#define MINIAUDIO_IMPLEMENTATION", "")

    # Use miniaudio's C99 declarations. c2m advertises C11 but rejects
    # _Alignas on structure fields. x86-64 uses natural alignment here.
    replace(vendor / "miniaudio/miniaudio.h", inc / "miniaudio.h",
            "(__STDC_VERSION__ >= 201112L)", "0")

    # Select SDL's portable C byte swaps instead of its GCC inline assembly.
    (inc / "SDL3").mkdir()
    replace(vendor / "sdl3/include/SDL3/SDL_endian.h", inc / "SDL3/SDL_endian.h",
            "defined(__x86_64__)", "0")
    # A missing final initializer already zeroes the entire trailing array.
    (inc / "gui").mkdir()
    (inc / "port_plot.h").write_bytes((native / "port_plot.h").read_bytes())
    replace(native / "gui/plot_view.h", inc / "gui/plot_view.h",
            "l->failed,{0}", "l->failed")

    # c2m requires ASCII identifiers. Only rename Greek variables generated
    # by the math examples. Never transliterate strings or comments.
    token = re.compile(r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|/\*.*?\*/|//.*|([α-ω])''')
    def rename(match):
        return f"lm_mir_u{ord(match[1]):04x}" if match[1] else match[0]

    with source.open(encoding="utf-8") as original, (inc / "lmx.c").open("w", encoding="utf-8") as output:
        for line in original:
            if line.startswith("#include <lmx_sqlite3.c>"):
                line = "#include <sqlite3.h>\n"
            elif not line.isascii():
                line = token.sub(rename, line)
            output.write(line)


if __name__ == "__main__":
    prepare(*map(Path, sys.argv[1:]))
