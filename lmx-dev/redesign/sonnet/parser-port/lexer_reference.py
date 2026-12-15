"""Write the lexer reference of tests/lexer.lm2 from the former P0 scanners themselves.

usage: python -I -B lexer_reference.py GRAPH_TRANS_C OUTPUT

GRAPH_TRANS_C is the C of a former stage built from the frozen p0_text.lm2 and p0_scan.lm2 (493f3d277), for example
build2/opus-lw/stage-win-s5-19/opus-win-s5-19-graph02/graph_trans.c. The 24 functions are cut out of it, compiled with
gcc (on PATH) beside a driver and asked about every file of tests/parser/current. A line of OUTPUT is the FNV-1a of the
file's bytes, the FNV-1a of the answers (in the order of tests/lexer.lm2) and the file's path from the repository.
The driver is C because the answers must come from the former C itself. The changes from it: == is two = atoms, a piece of one byte; the
former identifier classes answer by the word rule of the data grammar (a word is every byte outside its own); the compact
piece reads a word with the dots inside it, doubled ones too; a number is a C preprocessing number; the door atoms
of c. and py. are not asked (the parser knows none); and a Mix mark glued inside a word or a number is cut out of it: a byte of
a word directly before the first { of the marks that follow one another, one directly after the last } (the author, 10 December
2026, grammar 19: `fo{# c}r` is the one word `for`), so the piece goes on across the marks.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

NAMES = """is_horizontal_space is_line_break line_break_width_at is_field_space is_field_separator
is_quoted_token_boundary starts_python_string is_decimal_digit scan_registry_compact_atom_piece
is_bare_identifier_start is_bare_identifier_rest is_hex_digit scan_number_token scan_c_quoted_token
starts_c_prefixed_quote scan_c_char_token scan_c_prefixed_quote_token surface_prefix_length starts_c_surface_atom
surface_tail_is_empty is_c_surface_top_boundary scan_c_surface_atom scan_c_surface_piece
scan_compact_atom_piece""".split()

DRIVER = r"""
#include <stdio.h>
#include <stdlib.h>

static unsigned hash;

static void fold(size_t answer) {
    hash = (hash ^ (unsigned)answer) * 16777619u;
}

/* the one change of the port: == is no composite sign, so the piece at its first = is that = alone */
static size_t split(const char *t, size_t stop, size_t i, size_t answer) {
    return i + 1 < stop && t[i] == '=' && t[i + 1] == '=' ? i + 1 : answer;
}

/* the words of the port: a dot stays in a word unless (, : or a sign other than a dot follows it; and no door atom is
   read */
static int word_byte(char c) {
    return c != 0 && strchr(" \t\r\n,;()[]{}#`\"'=:.\\?+-*/%!<>&|^~", c) == 0;
}

static int inner_dot(const char *t, size_t stop, size_t i) {
    return i < stop && t[i] == '.' && (i + 1 >= stop || t[i + 1] == '.' || (t[i + 1] != '(' && (t[i + 1] == 0
        || strchr("=:\\?+-*/%!<>&|^~", t[i + 1]) == 0)));
}

/* the Mix cut (the author, 10 December): past the } of the mark whose { stands at i, its strings, characters and comments passed
   whole; 0 where it never closes inside stop */
static size_t mark_close(const char *t, size_t stop, size_t i) {
    size_t depth = 0;
    while (i < stop) {
        char c = t[i];
        if ((c == '"' || c == '\'') && !(i + 2 < stop && t[i + 1] == c && t[i + 2] == c)) {
            size_t j = i + 1;
            while (j < stop && t[j] != c && t[j] != '\n')
                j += t[j] == '\\' ? 2 : 1;
            i = j < stop && t[j] == c ? j + 1 : i + 1;
            continue;
        }
        if (c == '#' && i + 1 < stop && strchr(" \t\r\n}", t[i + 1]) != 0) {
            while (i < stop && t[i] != '\n' && t[i] != '}')
                i++;
            continue;
        }
        if (c == '{')
            depth++;
        else if (c == '}' && depth != 0 && --depth == 0)
            return i + 1;
        i++;
    }
    return 0;
}

/* where the marks glued inside a word end, from the { at i: a byte of a word stands before the first and one after the last, the
   marks follow one another with no space; 0 where they stand elsewhere or one never closes */
static size_t glued(const char *t, size_t stop, size_t i) {
    size_t k = i;
    if (i == 0 || i >= stop || t[i] != '{' || !word_byte(t[i - 1]))
        return 0;
    while (k < stop && t[k] == '{') {
        size_t past = mark_close(t, stop, k);
        if (past == 0)
            return 0;
        k = past;
    }
    if (k >= stop || !word_byte(t[k]))
        return 0;
    return k;
}

/* a number of the port: from a digit, or a dot and a digit, through word bytes, a dot that ( does not follow, the marks glued
   inside it and a sign right after e, E, p or P */
static int pp_number(const char *t, size_t stop, size_t i, size_t *end) {
    size_t j = i + 1;
    *end = i;
    if (!(i < stop && ((t[i] >= '0' && t[i] <= '9') || (t[i] == '.' && i + 1 < stop && t[i + 1] >= '0' && t[i + 1] <= '9'))))
        return 0;
    while (j < stop) {
        size_t past;
        if (word_byte(t[j]) || (t[j] == '.' && (j + 1 >= stop || t[j + 1] != '('))) {
            j++;
            continue;
        }
        past = glued(t, stop, j);
        if (past != 0) {
            j = past;
            continue;
        }
        if ((t[j] == '+' || t[j] == '-') && strchr("eEpP", t[j - 1]) != 0) {
            j++;
            continue;
        }
        break;
    }
    *end = j;
    return 1;
}

static size_t compact(const char *t, size_t stop, size_t i) {
    size_t end;
    if (i < stop && !lm_p0_starts_c_prefixed_quote(t, stop, i) && word_byte(t[i]) && !(t[i] >= '0' && t[i] <= '9')) {
        size_t j = i + 1;
        while (j < stop) {
            size_t past;
            if (word_byte(t[j]) || inner_dot(t, stop, j)) {
                j++;
                continue;
            }
            past = glued(t, stop, j);
            if (past == 0)
                break;
            j = past;
        }
        return j;
    }
    if (pp_number(t, stop, i, &end))
        return end;
    return split(t, stop, i, lm_p0_scan_compact_atom_piece(t, stop, i));
}

static void answers(const char *t, size_t i, size_t stop) {
    size_t number_end = 0;
    int number;
    fold(lm_p0_line_break_width_at(t, stop, i));
    fold((size_t)lm_p0_starts_python_string(t, stop, i));
    fold(lm_p0_scan_c_quoted_token(t, stop, i));
    fold(lm_p0_scan_c_char_token(t, stop, i));
    fold(lm_p0_scan_c_prefixed_quote_token(t, stop, i));
    fold((size_t)lm_p0_starts_c_prefixed_quote(t, stop, i));
    number = pp_number(t, stop, i, &number_end);
    fold((size_t)number);
    fold(number_end);
    fold(split(t, stop, i, lm_p0_scan_registry_compact_atom_piece(t, stop, i)));
    fold(compact(t, stop, i));
}

static size_t classes(char c) {
    return (size_t)lm_p0_is_horizontal_space(c) + 2u * lm_p0_is_line_break(c) + 4u * lm_p0_is_field_space(c)
        + 8u * lm_p0_is_field_separator(c) + 16u * lm_p0_is_quoted_token_boundary(c) + 32u * lm_p0_is_decimal_digit(c)
        + 64u * lm_p0_is_bare_identifier_start(c) + 128u * lm_p0_is_bare_identifier_rest(c)
        + 256u * lm_p0_is_hex_digit(c);
}

int main(int argc, char **argv) {
    int a;
    for (a = 1; a < argc; ++a) {
        FILE *f = fopen(argv[a], "rb");
        static char text[1 << 20];
        size_t count, i, extent;
        unsigned source;
        if (!f) return 2;
        count = fread(text, 1, sizeof text, f);
        fclose(f);
        if (count == sizeof text) return 3;
        hash = 2166136261u;
        for (i = 0; i < count; ++i) fold((size_t)(unsigned char)text[i]);
        source = hash;
        hash = 2166136261u;
        for (i = 0; i < count; ++i) {
            fold(classes(text[i]));
            for (extent = 0; extent < 4; ++extent) {
                size_t stop = i + extent > count ? count : i + extent;
                answers(text, i, stop);
            }
            answers(text, i, count);
        }
        printf("%08x %08x %s\n", source, hash, argv[a]);
    }
    return 0;
}
"""


# the word rule that replaces the former identifier classes (Text\value\is_word_byte)
WORD = r"""strchr(" \t\r\n,;()[]{}#`\"'=:.\\?+-*/%!<>&|^~", {c}) == 0 && {c} != 0"""
RULES = {"is_bare_identifier_start": "(" + WORD + ") && !({c} >= '0' && {c} <= '9')",
         "is_bare_identifier_rest": WORD}


def former(source):
    protos, bodies = [], []
    for name in NAMES:
        match = re.search(r"^([A-Za-z_][A-Za-z0-9_ \*]*?) lm_p0_%s\(([^)]*)\)\s*\n\{.*?^\}" % name, source,
                          re.M | re.S)
        if match is None:
            raise SystemExit("no definition of lm_p0_" + name)
        protos.append(f"{match.group(1)} lm_p0_{name}({match.group(2)});")
        if name in RULES:
            byte = match.group(2).split()[-1]
            rule = RULES[name].replace("{c}", byte)
            bodies.append(f"{match.group(1)} lm_p0_{name}({match.group(2)})\n{{\n    return {rule};\n}}")
        else:
            bodies.append(match.group(0))
    head = "typedef unsigned char uchar;\n#include <ctype.h>\n#include <stddef.h>\n#include <string.h>\n"
    return "\n".join([head, *protos, "", *bodies])


def main():
    stage, output = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    root = pathlib.Path(__file__).resolve().parents[4]
    files = subprocess.run(["git", "ls-files", "-z", "--", "tests/parser/current/*.lmx"], cwd=root, check=True,
                           capture_output=True).stdout.decode("utf-8").split("\0")
    files = sorted(name for name in files if name)
    with tempfile.TemporaryDirectory() as work:
        work = pathlib.Path(work)
        code = former(stage.read_text(encoding="utf-8", errors="replace")) + "\n" + DRIVER
        (work / "reference.c").write_text(code, encoding="utf-8", newline="\n")
        subprocess.run(["gcc", "-std=c99", str(work / "reference.c"), "-o", str(work / "reference")], check=True)
        lines = []
        for start in range(0, len(files), 100):
            run = subprocess.run([str(work / "reference"), *files[start:start + 100]], cwd=root, check=True,
                                 capture_output=True)
            lines += run.stdout.decode("utf-8").splitlines()
    output.write_text("".join(line + "\n" for line in lines), encoding="utf-8", newline="\n")
    print(len(lines), "files")


main()
