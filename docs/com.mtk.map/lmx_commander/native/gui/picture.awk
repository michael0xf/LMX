# Attach the optional viewer at the existing document lifecycle boundaries.
# Refuse a partial assembly when a shared method is renamed.
$0 ~ /^    [a-zA-Z]+:$/ { section=$1 }
studio && (section=="math:" || section=="mathKey:") && $0 ~ /^        (draw|press|close):$/ { method=$1 }
studio && (section=="math:" || section=="mathKey:") && $0=="            return: 0" {
    if (method=="draw:")   { print "            return: NcMath.sheet\\draw(p)"; drawMath++ }
    if (method=="close:")  { print "            return: NcMath.app\\close(p)"; closeMath++ }
    if (method=="press:")  { print "            return: NcMath.key\\press(p k)"; pressMath++ }
    next
}
studio && section=="panel:" && $0=="        tick:" {
    print
    print "            if: p\\mode = 16"
    print "                return: NcMath.app\\tick(p)"
    tickMath++
    next
}
studio { print; next }
section=="history:" && $1=="remember:" {
    print
    print "            if: c.nc_picture_active() && NcStudio\\State\\bound = 0"
    print "                c.nc_picture_close()"
    print "                return: 1"
    closed++
    next
}
section=="history:" && $1=="restore:" {
    print
    print "            if: State\\editable = 0 && c.nc_picture_name(State\\filename)"
    print "                c.nc_picture_load(CmdText\\State\\input CmdText\\progress\\size())"
    print "                return: 1"
    opened++
    next
}
section=="reader:" && $1=="paint:" {
    print
    print "            if: c.nc_picture_active() && NcStudio\\State\\bound = 0"
    print "                return: photograph\\paint(p)"
    painted++
    next
}
section=="editing:" && $0=="            if: k = 1004 && State\\editable = 0" {
    print "            if: c.nc_picture_active() && NcStudio\\State\\bound = 0"
    print "                return: photoKey\\press(p k)"
    pressed++
}

# F4 uses the same immutable input and decoder as F3. Never open binary
# images as writable text while waiting for the worker.
section=="document:" && index($0,"CmdText\\file\\open(path edit)") {
    print "            paintImage :int edit && c.nc_picture_name(path)"
    print "            if: paintImage"
    print "                edit := 0"
    editImage++
}
section=="document:" && $0=="            return: opened\\show(path edit)" {
    print "            if: paintImage"
    print "                opened\\show(path 0)"
    print "                return: NcPaint.start\\edit(1)"
    enterPaint++
}
section=="tool:" && $1=="choose:" {
    print
    print "            if: c.strcmp(key \"PAINT\") = 0"
    print "                return: NcPaint.menu\\open(p)"
    print "            if: c.strcmp(key \"MATH\") = 0"
    print "                return: NcMath.app\\open(p)"
    choosePaint++
    next
}
section=="panel:" && $1=="paint:" {
    print
    print "            if: p = NcChild\\State\\graphic"
    print "                NcChild.inset\\enter(p)"
    print "                NcPaint.screen\\draw(p\\w p\\h)"
    print "                return: NcChild.inset\\leave(p)"
    drawPaint++
    next
}
section=="event:" && $3=="NcKeyPanel\\route\\input(k)" {
    print "            if: NcChild\\State\\graphic = side\\get(State\\side) && State\\popup = 0 && k > 0 && k != 1201 && k != 1521"
    print "                view :@Page side\\get(State\\side)"
    print "                NcChild.inset\\enter(view)"
    print "                NcPaint.key\\press(k)"
    print "                NcChild.inset\\leave(view)"
    print "                return: 1"
    keyPaint++
}
END {if (studio && (drawMath!=1 || closeMath!=1 || pressMath!=1 || tickMath!=1)) exit 2}
END {if (!studio && (editImage!=1 || enterPaint!=1 || choosePaint!=1 || drawPaint!=1 || keyPaint!=1)) exit 2}
{ print }
END { if (!studio && (opened!=1 || closed!=1 || pressed!=1 || painted!=1)) exit 2 }
