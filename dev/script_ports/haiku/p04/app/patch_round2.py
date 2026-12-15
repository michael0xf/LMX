"""Round-2 corrections of check_lmx_sources (items 1-9 of Sonnet's message). Replaces whole functions by name
in p4_core.lm2, together with the comment lines directly above them. Run inside the application folder."""
from pathlib import Path

CORE = Path(__file__).resolve().parent / "p4_core.lm2"
src = CORE.read_text(encoding="utf-8")
lines = src.split("\n")


def block_bounds(name):
    start = None
    for i, line in enumerate(lines):
        if line.startswith("fn: " + name + " "):
            start = i
            break
    assert start is not None, name
    j = start
    while j > 0 and lines[j - 1].startswith("#"):
        j -= 1
    end = None
    for k in range(start, len(lines)):
        if lines[k] == "end: " + name:
            end = k
            break
    assert end is not None, name
    return j, end


def replace_fn(name, new_text):
    global lines
    a, b = block_bounds(name)
    new_lines = new_text.strip("\n").split("\n") if new_text.strip() else []
    lines = lines[:a] + new_lines + lines[b + 1:]


NEW = {}

NEW["p4_normalize"] = r'''
# Python Path(str) on Windows, as text, with the root split measured on Python 3.14: a UNC root keeps its server
# and share, a device prefix keeps its parts, any character followed by ":" is a drive, "." and empty parts are
# dropped, "/" becomes "\". An empty result is ".".
fn: p4_find_sep (char@: p; size_t: n; size_t: from) size_t
    size_t: k from
    while: k < n && p[k] != 92
        k := k + 1U
    ---
    return: k
end: p4_find_sep

fn: p4_normalize (char@: raw) char@
    size_t: n c.strlen(raw)
    char@: p c.malloc(n + 4U)
    char@: out c.malloc(n + 4U)
    if: p = 0 || out = 0
        return: "."
    ---
    size_t: q 0U
    while: q < n
        if: raw[q] = 47
            p[q] := 92
        else:
            p[q] := raw[q]
        ---
        q := q + 1U
    ---
    p[n] := 0
    size_t: dend 0U
    size_t: at 0U
    int: root 0
    if: n >= 2U && p[0] = 92 && p[1] = 92
        size_t: s1 p4_find_sep(p, n, 2U)
        if: s1 >= n
            dend := n
            at := n
        else:
            size_t: s2 p4_find_sep(p, n, s1 + 1U)
            if: s2 >= n
                int: device 0
                if: s1 = 3U && (p[2] = 63 || p[2] = 46)
                    device := 1
                ---
                dend := n
                at := n
                if: s1 > 2U && s1 + 1U < n && device = 0
                    root := 1
                ---
            else:
                dend := s2
                at := s2 + 1U
                root := 1
            ---
        ---
    else:
        if: n >= 2U && p[1] = 58
            dend := 2U
            at := 2U
            if: n > 2U && p[2] = 92
                root := 1
                at := 3U
            ---
        else:
            if: n >= 1U && p[0] = 92
                root := 1
                at := 1U
            ---
        ---
    ---
    size_t: o 0U
    size_t: k 0U
    while: k < dend
        out[o] := p[k]
        o := o + 1U
        k := k + 1U
    ---
    if: root != 0
        out[o] := 92
        o := o + 1U
    ---
    size_t: parts 0U
    size_t: w at
    while: w < n
        size_t: s w
        while: w < n && p[w] != 92
            w := w + 1U
        ---
        size_t: e w
        if: e > s && (e - s != 1U || p[s] != 46)
            if: parts > 0U
                out[o] := 92
                o := o + 1U
            ---
            size_t: z s
            while: z < e
                out[o] := p[z]
                o := o + 1U
                z := z + 1U
            ---
            parts := parts + 1U
        ---
        while: w < n && p[w] = 92
            w := w + 1U
        ---
    ---
    if: o = 0U
        out[0] := 46
        o := 1U
    ---
    out[o] := 0
    return: out
end: p4_normalize
'''

NEW["p4_key"] = r'''
# Lookup key of a normalized path: Unicode simple lowercase per code point (Windows case-insensitive comparison);
# U+0130 takes its full lowercase mapping, U+0069 U+0307, as str.lower() does.
fn: p4_key (char@: norm) char@
    size_t: n c.strlen(norm)
    size_t: kcap 4U * n + 8U
    char@: kb c.malloc(kcap)
    if: kb = 0
        return: norm
    ---
    size_t: kl 0U
    kb[0] := 0
    size_t: i 0U
    while: i < n
        unsigned: cp 0U
        size_t: w p4_decode(norm, n, i, @ cp)
        if: cp = 304U
            p4_put_cp(@ kb, @ kl, @ kcap, 105U)
            p4_put_cp(@ kb, @ kl, @ kcap, 775U)
        else:
            p4_put_cp(@ kb, @ kl, @ kcap, uc_simple_lower(cp))
        ---
        i := i + w
    ---
    return: kb
end: p4_key
'''

NEW["p4_suffix_ok"] = r'''
# Python Path.suffix of a name (genericpath._splitext): leading dots are skipped, the suffix starts at the last dot.
# Returns the index where the suffix starts, or the length of the name when there is none.
fn: p4_suffix_at (char@: name) size_t
    size_t: n c.strlen(name)
    size_t: lead 0U
    while: lead < n && name[lead] = 46
        lead := lead + 1U
    ---
    size_t: dot n
    size_t: k lead
    while: k < n
        if: name[k] = 46
            dot := k
        ---
        k := k + 1U
    ---
    return: dot
end: p4_suffix_at

# Suffix of the last component is one of .lmx, .lm2, .lm3 (case-sensitive, as the directory scan uses it).
fn: p4_suffix_ok (char@: name) int
    size_t: n c.strlen(name)
    size_t: sfx p4_suffix_at(name)
    if: sfx >= n
        return: 0
    ---
    if: c.strcmp(name + sfx, ".lmx") = 0 || c.strcmp(name + sfx, ".lm2") = 0 || c.strcmp(name + sfx, ".lm3") = 0
        return: 1
    ---
    return: 0
end: p4_suffix_ok
'''

NEW["p4_is_lm2"] = r'''
# Python Path.suffix == ".lm2" on the last component of a normalized path.
fn: p4_is_lm2 (char@: norm) int
    char@: nm p4_basename(norm)
    size_t: n c.strlen(nm)
    size_t: sfx p4_suffix_at(nm)
    if: sfx >= n
        return: 0
    ---
    return: c.strcmp(nm + sfx, ".lm2") = 0
end: p4_is_lm2
'''

NEW["p4_has_bad_name_char"] = ""

NEW["p4_read_all"] = r'''
# Reads a file the way the reference does: open (errno on failure), then 8192-byte blocks. Each block is decoded
# before the next one is read, so a decoding error in an earlier block wins over a later read error.
# stage: 0 ok, 1 open failed (code = errno), 2 read failed (code = errno), 3 decoding failed (msg = text).
fn: p4_read_text (char@: path; size_t@: len; size_t@: stage; size_t@: code; char@@: msg) char@
    len[0] := 0U
    stage[0] := 0U
    code[0] := 0U
    msg[0] := 0
    c.FILE@: f os_file_open(path, "rb")
    if: f = 0
        stage[0] := 1U
        code[0] := (cast: (size_t) c.errno)
        return: 0
    ---
    size_t: cap 16384U
    char@: buf c.malloc(cap + 1U)
    if: buf = 0
        c.fclose(f)
        stage[0] := 2U
        code[0] := 12U
        return: 0
    ---
    size_t: got 0U
    size_t: pos 0U
    size_t: pend 0U
    size_t: es 0U
    size_t: ee 0U
    size_t: kind 0U
    size_t: pp 0U
    size_t: errbase 0U
    int: bad 0
    int: eof 0
    while: eof = 0 && bad = 0
        if: got + 8192U + 1U > cap
            size_t: ncap cap * 2U + 8192U
            char@: grown (cast: (char@) c.realloc(buf, ncap + 1U))
            if: grown = 0
                c.free(buf)
                c.fclose(f)
                stage[0] := 2U
                code[0] := 12U
                return: 0
            ---
            buf := grown
            cap := ncap
        ---
        size_t: r c.fread(buf + got, 1U, 8192U, f)
        got := got + r
        if: r < 8192U && c.ferror(f) != 0
            stage[0] := 2U
            code[0] := (cast: (size_t) c.errno)
            c.free(buf)
            c.fclose(f)
            return: 0
        ---
        if: r < 8192U
            eof := 1
        ---
        if: got > pos
            size_t: start pos - pend
            if: p4_utf8_chunk(buf + start, got - start, 0, @ es, @ ee, @ kind, @ pp) != 0
                bad := 1
                errbase := start
            else:
                pend := pp
                pos := got
            ---
        ---
    ---
    if: bad = 0 && pend > 0U
        errbase := got - pend
        if: p4_utf8_chunk(buf + errbase, pend, 1, @ es, @ ee, @ kind, @ pp) != 0
            bad := 1
        ---
    ---
    c.fclose(f)
    if: bad != 0
        msg[0] := p4_decode_message(buf, errbase, es, ee, kind)
        stage[0] := 3U
        c.free(buf)
        return: 0
    ---
    buf[got] := 0
    len[0] := got
    return: buf
end: p4_read_text
'''

NEW["p4_oserror"] = r'''
# Python's OSError text for a failed open: "[Errno N] strerror: repr(path)".
fn: p4_oserror (char@: path; size_t: code) char@
    char@: rp p4_repr(path)
    size_t: cap c.strlen(rp) + 160U
    char@: out c.malloc(cap)
    if: out = 0
        return: rp
    ---
    c.snprintf(out, cap, "[Errno %d] %s: %s", (cast: (int) code), c.strerror((cast: (int) code)), rp)
    return: out
end: p4_oserror

# Python's OSError text for a failed read (no file name): "[Errno N] strerror".
fn: p4_readerror (size_t: code) char@
    char@: out c.malloc(160U)
    if: out = 0
        return: "read error"
    ---
    c.snprintf(out, 160U, "[Errno %d] %s", (cast: (int) code), c.strerror((cast: (int) code)))
    return: out
end: p4_readerror
'''

NEW["p4_utf8_file"] = r'''
# Python's UnicodeDecodeError text for the error found by p4_utf8_chunk; positions count from errbase.
fn: p4_decode_message (char@: buf; size_t: errbase; size_t: es; size_t: ee; size_t: kind) char@
    char@: reason "unexpected end of data"
    if: kind = 1U
        reason := "invalid start byte"
    ---
    if: kind = 2U
        reason := "invalid continuation byte"
    ---
    char@: text c.malloc(256U)
    if: text = 0
        return: "'utf-8' codec can't decode"
    ---
    if: ee - es = 1U
        c.snprintf(text, 256U, "'utf-8' codec can't decode byte 0x%02x in position %zu: %s", (cast: (unsigned) ((cast: (unsigned) buf[errbase + es]) & 255U)), es, reason)
    else:
        c.snprintf(text, 256U, "'utf-8' codec can't decode bytes in position %zu-%zu: %s", es, ee - 1U, reason)
    ---
    return: text
end: p4_decode_message
'''

NEW["p4_is_positional"] = r'''
# Prefix test of argparse abbreviations: pre is a prefix of word.
fn: p4_prefix_of (char@: pre; char@: word) int
    size_t: lp c.strlen(pre)
    if: lp > c.strlen(word)
        return: 0
    ---
    return: c.strncmp(word, pre, lp) = 0
end: p4_prefix_of

fn: p4_ignored_msg (char@: value) char@
    return: txt_cat("argument -h/--help: ignored explicit argument ", p4_repr(value))
end: p4_ignored_msg

# The short "-h" cluster as consume_optional reads it: "-hx" is help, "-h-x" and "-hh-x" are errors.
fn: p4_short_help (char@: tok; char@@: msg) int
    size_t: n c.strlen(tok)
    size_t: e 2U
    while: 1 = 1
        if: e >= n
            return: 1
        ---
        if: tok[e] = 45
            msg[0] := p4_ignored_msg(tok + e)
            return: 5
        ---
        if: tok[e] != 104
            return: 1
        ---
        e := e + 1U
        if: e >= n
            return: 1
        ---
        if: tok[e] = 61
            msg[0] := p4_ignored_msg(tok + e + 1U)
            return: 5
        ---
    ---
    return: 1
end: p4_short_help

# Classification of one token as argparse does in _parse_optional. Returns 0 for a value; 1 for help; 2 for
# --report with the explicit value in val; 3 for --report whose value is the next token; 4 for an unknown option;
# 5 for an argparse error whose text is in msg.
fn: p4_option_action (char@: tok; char@@: val; char@@: msg) int
    size_t: n c.strlen(tok)
    if: n < 2U || tok[0] != 45
        return: 0
    ---
    if: c.strcmp(tok, "-h") = 0 || c.strcmp(tok, "--help") = 0
        return: 1
    ---
    if: c.strcmp(tok, "--report") = 0
        return: 3
    ---
    size_t: eqp 0U
    while: eqp < n && tok[eqp] != 61
        eqp := eqp + 1U
    ---
    if: eqp < n
        char@: head txt_ndup(tok, eqp)
        if: c.strcmp(head, "-h") = 0 || c.strcmp(head, "--help") = 0
            msg[0] := p4_ignored_msg(tok + eqp + 1U)
            return: 5
        ---
        if: c.strcmp(head, "--report") = 0
            val[0] := txt_dup(tok + eqp + 1U)
            return: 2
        ---
    ---
    if: tok[1] = 45
        char@: pre txt_ndup(tok, eqp)
        int: hm p4_prefix_of(pre, "--help")
        int: rm p4_prefix_of(pre, "--report")
        if: hm != 0 && rm != 0
            msg[0] := txt_cat(txt_cat("ambiguous option: ", tok), " could match --help, --report")
            return: 5
        ---
        if: hm != 0
            if: eqp < n
                msg[0] := p4_ignored_msg(tok + eqp + 1U)
                return: 5
            ---
            return: 1
        ---
        if: rm != 0
            if: eqp < n
                val[0] := txt_dup(tok + eqp + 1U)
                return: 2
            ---
            return: 3
        ---
    else:
        if: tok[1] = 104
            return: p4_short_help(tok, msg)
        ---
    ---
    if: (tok[1] >= 48 && tok[1] <= 57) || (tok[1] = 46 && tok[2] >= 48 && tok[2] <= 57)
        return: 0
    ---
    if: c.strchr(tok, 32) != 0
        return: 0
    ---
    return: 4
end: p4_option_action
'''

NEW["p4_parse"] = r'''
# Parses the command line like the script's argparse: -h, --help, --report PATH or --report=PATH, paths nargs='+'.
# Returns 0 on success, 2 on an argparse error (message printed), 3 when help was printed.
fn: p4_parse (int: argc; char@@: argv; char@@: report; char@@@: paths; size_t@: npaths; size_t@: cpaths; char@: prog) int
    int: i 1
    int: dd 0
    int: done 0
    int: run 0
    char@@: extras 0
    size_t: nx 0U
    size_t: cx 0U
    report[0] := 0
    while: i < argc
        char@: tok argv[i]
        if: dd = 0 && c.strcmp(tok, "--") = 0
            dd := 1
            i := i + 1
            continue
        ---
        char@: val 0
        char@: msg 0
        int: act 0
        if: dd = 0
            act := p4_option_action(tok, @ val, @ msg)
        ---
        if: act = 0
            if: done = 0
                vpush_char(paths, npaths, cpaths, tok)
                run := 1
            else:
                vpush_char(@ extras, @ nx, @ cx, tok)
            ---
            i := i + 1
            continue
        ---
        # an option ends the run of positional values
        if: run != 0
            done := 1
            run := 0
        ---
        if: act = 1
            return: p4_help(prog)
        ---
        if: act = 5
            return: p4_usage_error(prog, msg)
        ---
        if: act = 2
            report[0] := val
        ---
        if: act = 3
            char@: nv 0
            char@: nm 0
            if: i + 1 < argc && p4_option_action(argv[i + 1], @ nv, @ nm) = 0
                report[0] := argv[i + 1]
                i := i + 1
            else:
                return: p4_usage_error(prog, "argument --report: expected one argument")
            ---
        ---
        if: act = 4
            vpush_char(@ extras, @ nx, @ cx, tok)
        ---
        i := i + 1
    ---
    if: npaths[0] = 0U
        return: p4_usage_error(prog, "the following arguments are required: paths")
    ---
    if: nx > 0U
        char@: jm 0
        size_t: jl 0U
        size_t: jc 0U
        p4_puts(@ jm, @ jl, @ jc, "unrecognized arguments: ")
        size_t: ex 0U
        while: ex < nx
            if: ex > 0U
                p4_puts(@ jm, @ jl, @ jc, " ")
            ---
            p4_puts(@ jm, @ jl, @ jc, extras[ex])
            ex := ex + 1U
        ---
        return: p4_usage_error(prog, jm)
    ---
    return: 0
end: p4_parse
'''

for name in ["p4_normalize", "p4_key", "p4_suffix_ok", "p4_is_lm2", "p4_has_bad_name_char", "p4_read_all",
             "p4_oserror", "p4_utf8_file", "p4_is_positional", "p4_parse"]:
    replace_fn(name, NEW[name])

text = "\n".join(lines)

OLD_CHECK = """    size_t: n 0U
    size_t: rc 0U
    ctoks[0] := 0U
    char@: buf p4_read_all(display, @ n, @ rc)
    if: buf = 0
        vpush_char(errs, nerr, cerr, p4_oserror(display, rc))
        return: 0
    ---
    char@: umsg 0
    if: p4_utf8_file(buf, n, @ umsg) != 0
        vpush_char(errs, nerr, cerr, umsg)
        return: 0
    ---
"""
NEW_CHECK = """    size_t: n 0U
    size_t: rc 0U
    size_t: stg 0U
    ctoks[0] := 0U
    char@: umsg 0
    char@: buf p4_read_text(display, @ n, @ stg, @ rc, @ umsg)
    if: buf = 0
        if: stg = 1U
            vpush_char(errs, nerr, cerr, p4_oserror(display, rc))
        else:
            if: stg = 2U
                vpush_char(errs, nerr, cerr, p4_readerror(rc))
            else:
                vpush_char(errs, nerr, cerr, umsg)
            ---
        ---
        return: 0
    ---
"""
assert text.count(OLD_CHECK) == 1, text.count(OLD_CHECK)
text = text.replace(OLD_CHECK, NEW_CHECK)
CORE.write_text(text, encoding="utf-8", newline="\n")
print("patched", len(text.split("\n")), "lines; functions named:", text.count("\nfn: "))
for name in ["p4_has_bad_name_char", "p4_read_all", "p4_utf8_file", "p4_is_positional", "p4_utf8_file("]:
    print("leftover", name, text.count(name))
