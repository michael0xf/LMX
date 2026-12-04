"""Write one tiny L2 module per character-literal spelling, for the single-module check of a frontend.

    python -I -B make_char_lit_probes.py OUT_DIR

coder, 4 December 2026. Each module `fe_lit_<name>.lm2` holds one function comparing a byte with one character
constant, the way the sources of the build do (p0_parser.lm2:230). The spelling is written as source text: a
backslash and a letter are two bytes of the file, never a control byte.
"""
import sys
from pathlib import Path

SPELLINGS = [
    ("plain_a", "'a'"), ("esc_n", "'\\n'"), ("esc_r", "'\\r'"), ("esc_t", "'\\t'"), ("esc_0", "'\\0'"),
    ("esc_backslash", "'\\\\'"), ("esc_quote", "'\\''"), ("esc_dquote", "'\\\"'"), ("esc_v", "'\\v'"),
    ("esc_f", "'\\f'"), ("esc_a", "'\\a'"), ("esc_b", "'\\b'"), ("esc_q", "'\\?'"), ("hex41", "'\\x41'"),
    ("oct101", "'\\101'"), ("digit", "'7'"), ("space", "' '"), ("bracket", "'['"),
]


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, literal in SPELLINGS:
        text = (
            f"# fe_lit_{name}: the character constant {literal} in a comparison.\n"
            f"fn: fe_lit_{name} (const: (char@: source); size_t: p) int\n"
            f"    if: source[p] = {literal}\n"
            "        return: 1\n"
            "    ---\n"
            "    return: 0\n"
            f"end: fe_lit_{name}\n"
        )
        path = out / f"fe_lit_{name}.lm2"
        path.write_bytes(text.encode("ascii"))
        print(f"{path.name}: {literal}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
