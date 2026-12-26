# libclose.awk : the declarations of LMX_Fn_Receivers that a program names, whole and unchanged.
#   awk -f libclose.awk -v seeds="<file> <file> ..." <library source> <library source> ...  > zlib.lm2
# A block is a top-level declaration (column 0, `Name:`, `Name ::` or `Name :@`) with its indented lines. The files named in
# `seeds` (the example, its parts and the wrapper) ask for names; each block taken asks for more. A name the seeds declare
# themselves is never taken from the library. Blocks come out in the order of the library sources, one empty line between them.
function words(line, into,    t) {
    sub(/#.*$/, "", line)
    gsub(/"[^"]*"/, "\"\"", line)
    while (match(line, /[A-Za-z_][A-Za-z0-9_]*/)) {
        t = substr(line, RSTART, RLENGTH)
        into[t] = 1
        line = substr(line, RSTART + RLENGTH)
    }
}
BEGIN {
    count = split(seeds, list, " ")
    for (i = 1; i <= count; i++) {
        while ((getline line < list[i]) > 0) {
            words(line, asked)
            if (line ~ /^[A-Za-z_][A-Za-z0-9_]*[ \t]*(::|:@|:)/) {
                name = line; sub(/[ \t]*:.*$/, "", name); own[name] = 1
            }
        }
        close(list[i])
    }
}
FNR == 1 { current = "" }
/^#/ { next }
/^[ \t]*$/ { current = ""; next }
/^[A-Za-z_]/ {
    current = ""
    if ($0 ~ /^[A-Za-z_][A-Za-z0-9_]*[ \t]*(::|:@|:)/) {
        name = $0; sub(/[ \t]*:.*$/, "", name)
        if (!(name in text)) { order[++blocks] = name; current = name }
    }
}
current != "" { text[current] = text[current] $0 "\n" }
END {
    for (name in asked) if ((name in text) && !(name in own)) { take[name] = 1; queue[++tail] = name }
    head = 0
    while (head < tail) {
        name = queue[++head]
        split("", more)
        n = split(text[name], lines, "\n")
        for (i = 1; i <= n; i++) words(lines[i], more)
        for (w in more) if ((w in text) && !(w in take) && !(w in own)) { take[w] = 1; queue[++tail] = w }
    }
    for (i = 1; i <= blocks; i++) if (order[i] in take) printf "%s\n", text[order[i]]
}
