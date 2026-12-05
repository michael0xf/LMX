# Generator of the battery-str09 item-5 probes (helper, 5 Dec 2026).
# Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
# Writes the twelve S14 probes of STRINGS-2-PLAN.md plus the coder additions,
# byte-exact (LF endings; tabs/NUL/CR where the probe needs them).
#   python -I gen_battery_str09_probes.py OUT_DIR
import os
import sys

TAIL = b'sendMessage: exit(exit_code: 7; stdout: ""; stderr: "")\nreturn\n'


def prog(*lines):
    return b"".join(l + b"\n" for l in lines)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)

    def put(name, data):
        with open(os.path.join(out, name), "wb") as f:
            f.write(data)

    # S14 1 -- the ordinary triple-quoted form as a value (K16's example).
    put("str2_ord_triple.lm2", prog(
        b'c.puts("""x""")',
        TAIL))
    # S14 2 -- the single-quote kind.
    put("str2_single_series.lm2", prog(
        b"c.puts('''x''')",
        TAIL))
    # S14 3 -- D-96: four quotes produce three.
    put("str2_fence4_hello.lm2", prog(
        b'c.puts(""""hello"""")',
        TAIL))
    # S14 4 -- the graph-route block value.
    put("str2_block_value.lm2", prog(
        b"s:",
        b"===",
        b"hello",
        b"===",
        b"c.puts(s)",
        TAIL))
    # S14 5 -- the quotes_block_n3 shape printed: runs M > N lose one sign.
    put("str2_block_reduction.lm2", prog(
        b"s:",
        b"===",
        b"line one",
        b"==",
        b"====",
        b"=====",
        b"===",
        b"c.puts(s)",
        TAIL))
    # S14 6 -- a run of N mid-line stays whole; N+1 mid-line loses one; a full
    # line of exactly N would be the closer and cannot sit in the body.
    put("str2_block_midline_run.lm2", prog(
        b"s:",
        b"===",
        b'x"""y',
        b"x====y",
        b"===",
        b"c.puts(s)",
        TAIL))
    # S14 7 -- a literal code 0 byte inside a raw series (file needs -text when committed).
    zero = b'c.puts("""a\x00b""")\nc.puts("|after")\n' + TAIL
    put("str2_zero_byte.lmx", zero)
    # 7b -- the length of the same value observed on the run.
    put("str2_zero_byte_length.lmx",
        b'int: n length("""a\x00b""")\nc.printf("%d\\n", n)\n' + TAIL)
    # S14 8 -- another sign whole in the body.
    put("str2_other_kind.lm2", prog(
        b'c.puts("""x\'\'\'y""")',
        TAIL))
    # S14 9 -- the backslash is an ordinary sign in the raw form.
    put("str2_backslash_raw.lm2", prog(
        b'c.puts("""a\\nb""")',
        TAIL))
    # 9b -- contrast: the ordinary form keeps its C99 escape reading.
    put("str2_backslash_ord.lm2", prog(
        b'c.puts("a\\nb")',
        TAIL))
    # S14 10 -- unterminated: refusal at build, no effects.
    put("str2_unterminated.lm2", prog(
        b'c.puts("""x")',
        TAIL))
    # S14 11 -- the single character literal never becomes a series.
    put("str2_char_stays.lm2", prog(
        b"fn: checks () int",
        b"    char: 'a'",
        b"    char: 'x'",
        b"    return: 7",
        b"end: checks",
        b'sendMessage: exit(exit_code: checks(); stdout: ""; stderr: "")',
        b"return"))
    # S14 12 -- a raw series names a receiver part (the O4 observation).
    put("str2_name_contract.lm2", prog(
        b"doc:",
        b"'''part''': 5",
        b"end: doc",
        b"@: doc d",
        b'c.printf("%d\\n", d\\part)',
        TAIL))
    # Coder addition -- trailing spaces/tabs after the fences are layout.
    put("str2_fence_tail_layout.lm2",
        b"s:\n"
        b"===   \n"
        b"hello\n"
        b"===\t\n"
        b"c.puts(s)\n"
        b'c.puts("|")\n' + TAIL)
    # Coder addition -- an empty body gives an empty value.
    put("str2_block_empty_body.lm2", prog(
        b"s:",
        b"===",
        b"===",
        b"c.puts(s)",
        b'c.puts("|")',
        TAIL))
    # Coder addition -- an LF file whose first empty body line is written CRLF.
    put("str2_block_crlf_first_empty.lm2",
        b"s:\n"
        b"===\n"
        b"\r\n"
        b"===\n"
        b"c.puts(s)\n"
        b'c.puts("|")\n' + TAIL)
    # Coder addition -- single CRs as the breaks of the body.
    put("str2_block_cr_breaks.lm2",
        b"s:\n"
        b"===\n"
        b"line A\rline B\r"
        b"===\n"
        b"c.puts(s)\n"
        b'c.puts("|")\n' + TAIL)
    # Coder addition -- a CRLF block without CR at the breaks adjacent to the fences.
    put("str2_block_crlf_bare_ends.lm2",
        b"s:\r\n"
        b"===\n"
        b"hello\r\n"
        b"===\r\n"
        b"c.puts(s)\r\n"
        b'c.puts("|")\r\n' + TAIL)
    print("wrote", len(os.listdir(out)), "files to", out)


if __name__ == "__main__":
    main()
