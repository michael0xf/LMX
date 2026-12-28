# The bootstrap Tool parses square operators but cannot emit them yet.
# Expand only the two fixed-shape products in Math. Keep math.lm2 as the
# source for both the native build and the examples in the reader.
$2 ~ /^:\[[0-9]+\](\[[0-9]+\])?double$/ {
    split($2, dim, /[][]/)
    rows[$1] = dim[2]
    cols[$1] = dim[4]
}
$2 == ":=" && ($4 == "[*]" || $4 == "[*:") {
    dst = $1
    lhs = $3
    rhs = $NF
    outer = ($4 == "[*:")
    if (!rows[dst] || !cols[dst] || dst == lhs || dst == rhs ||
        rows[dst] != rows[lhs] ||
        (outer && (NF != 6 || $5 != "()]" || cols[lhs] || cols[rhs] || cols[dst] != rows[rhs])) ||
        (!outer && (NF != 5 || cols[lhs] != 2 || rows[rhs] != 2 || cols[dst] != cols[rhs]))) {
        print "Unsupported Math expression: " $0 > "/dev/stderr"
        exit 1
    }
    pad = substr($0, 1, index($0, dst) - 1)
    print pad "rowIndex :int 0"
    print pad "while: rowIndex < " rows[dst]
    print pad "    colIndex :int 0"
    print pad "    while: colIndex < " cols[dst]
    cell = pad "        " dst "[rowIndex][colIndex] := "
    if (outer)
        print cell lhs "[rowIndex] * " rhs "[colIndex]"
    else
        print cell lhs "[rowIndex][0] * " rhs "[0][colIndex] + " lhs "[rowIndex][1] * " rhs "[1][colIndex]"
    print pad "        colIndex += 1"
    print pad "    rowIndex += 1"
    next
}
{ print }
