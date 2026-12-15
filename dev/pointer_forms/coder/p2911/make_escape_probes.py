"""Write tiny L2 modules that use the escape sequences in other contexts, for the single-module check of a frontend.

    python -I -B make_escape_probes.py OUT_DIR

coder, 4 December 2026. Contexts other than a comparison: a declaration's value, an assignment, a return value and
an ordinary string literal. The escapes are written as source text (a backslash and a letter).
"""
import sys
from pathlib import Path

MODULES = {
    "fe_esc_decl_r": "fn: fe_esc_decl_r () int\n    char: c '\\r'\n    if: c = 13\n        return: 1\n    ---\n    return: 0\nend: fe_esc_decl_r\n",
    "fe_esc_decl_n": "fn: fe_esc_decl_n () int\n    char: c '\\n'\n    if: c = 10\n        return: 1\n    ---\n    return: 0\nend: fe_esc_decl_n\n",
    "fe_esc_assign_r": "fn: fe_esc_assign_r () int\n    char: c 0\n    c := '\\r'\n    if: c = 13\n        return: 1\n    ---\n    return: 0\nend: fe_esc_assign_r\n",
    "fe_esc_assign_n": "fn: fe_esc_assign_n () int\n    char: c 0\n    c := '\\n'\n    if: c = 10\n        return: 1\n    ---\n    return: 0\nend: fe_esc_assign_n\n",
    "fe_esc_ret_r": "fn: fe_esc_ret_r () char\n    return: '\\r'\nend: fe_esc_ret_r\n",
    "fe_esc_ret_n": "fn: fe_esc_ret_n () char\n    return: '\\n'\nend: fe_esc_ret_n\n",
    "fe_esc_str_rn": "fn: fe_esc_str_rn (c.FILE@: out) int\n    if: c.fputs(\"a\\r\\n\", out) < 0\n        return: 1\n    ---\n    return: 0\nend: fe_esc_str_rn\n",
    "fe_esc_str_n": "fn: fe_esc_str_n (c.FILE@: out) int\n    if: c.fputs(\"a\\nb\", out) < 0\n        return: 1\n    ---\n    return: 0\nend: fe_esc_str_n\n",
    "fe_esc_str_plain": "fn: fe_esc_str_plain (c.FILE@: out) int\n    if: c.fputs(\"abc\", out) < 0\n        return: 1\n    ---\n    return: 0\nend: fe_esc_str_plain\n",
    "fe_esc_cmp_t": "fn: fe_esc_cmp_t (const: (char@: source); size_t: p) int\n    if: source[p] = '\\t'\n        return: 1\n    ---\n    return: 0\nend: fe_esc_cmp_t\n",
}


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, text in MODULES.items():
        (out / f"{name}.lm2").write_bytes((f"# {name}: an escape sequence in another context.\n" + text).encode("ascii"))
        print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
