# walkwrap.awk <example file> ... : a wrapper that takes the address of every method of the example's structures, so the translator
# walks each of them and names what it refuses, with no arguments to invent. It says nothing about answers: it is the first pass.
# A method is a child with a body, four spaces deep, of a top-level `Name:` block.
function put(area, name) { printf "        m%d :@ @(%s\\%s)\n", ++count, area, name }
BEGIN { print "ZProbe:\n    return: int\n    run:" }
function close_grand() { if (grand != "" && deep) { put(area "\\" child, grand); grands++ } grand = ""; deep = 0 }
# a child that only holds named blocks is an area of its own: its methods are walked, not the area itself (to walk it would read the blocks as calls)
function close_child() { close_grand(); if (child != "" && body && !(grands && !statements)) put(area, child); child = ""; body = 0; grands = 0; statements = 0 }
FNR == 1 { close_child(); area = "" }
/^[^ \t#]/ {
    close_child(); area = ""
    if ($0 ~ /^[A-Za-z_][A-Za-z0-9_]*[ \t]*:[ \t]*(#.*)?$/) { area = $0; sub(/[ \t]*:.*$/, "", area) }
    next
}
area == "" { next }
/^[ \t]*(#.*)?$/ { next }
/^    [^ \t]/ {
    close_child()
    line = substr($0, 5)
    if (line ~ /^[A-Za-z_][A-Za-z0-9_]*:([ \t]|$)/) {
        child = line; sub(/:.*$/, "", child)
        if (child ~ /^(return|const|catch|throws|context|import|int|uint|char|schar|uchar|bool|double|float|long|ulong|short|ushort|size_t|void|lmx|string)$/) { child = ""; next }
        tail = line; sub(/^[A-Za-z_][A-Za-z0-9_]*:/, "", tail); sub(/#.*$/, "", tail); gsub(/[ \t]/, "", tail)
        body = (tail != "")
    }
    next
}
# a named block inside a child, not a control form: the child holds methods of its own
child != "" && /^        [A-Za-z_][A-Za-z0-9_]*:[ \t]*(#.*)?$/ {
    close_grand(); body = 1
    grand = substr($0, 9); sub(/:.*$/, "", grand)
    if (grand ~ /^(if|else|while|for|each|catch|return|switch|case|finally|throws|const|context|import|until|do|int|char|bool|double|post|ask|answer|timeout|retryable|retry|sys|merge|copy|receive|finally)$/) { grand = ""; statements = 1 }
    next
}
/^        [^ \t]/ { close_grand(); if (child != "") { body = 1; if ($0 !~ /^        (@:|\[\]|[A-Za-z_][A-Za-z0-9_]* +:|int:|char:|return:|end:)/) statements = 1 }; next }
/^            / { if (grand != "") deep = 1; if (child != "") body = 1 }
END { close_child(); print "        return: 0" }
