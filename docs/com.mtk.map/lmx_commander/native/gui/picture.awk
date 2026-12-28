# Attach the optional viewer at the existing document lifecycle boundaries.
# Refuse a partial assembly when a shared method is renamed.
$0 ~ /^    [a-zA-Z]+:$/ { section=$1 }
section=="history:" && $1=="remember:" {
    print
    print "            if: c.nc_picture_active()"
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
    print "            if: c.nc_picture_active()"
    print "                return: photograph\\paint(p)"
    painted++
    next
}
section=="editing:" && $0=="            if: k = 1004 && State\\editable = 0" {
    print "            if: c.nc_picture_active()"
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
    print "                listing\\close(p)"
    print "                return: NcMath.app\\open()"
    choosePaint++
    next
}
section=="surface:" && $1=="NcConsole\\frame\\begin()" {
    print
    print "            if: c.nc_paint_active()"
    print "                return: NcPaint.screen\\draw(w h)"
    print "            if: NcMath\\State\\active"
    print "                return: NcMath.screen\\draw(w h)"
    drawPaint++
    next
}
section=="event:" && $1=="press:" {
    print
    print "            if: c.nc_paint_active() && k >= 0 && k != 1201"
    print "                return: NcPaint.key\\press(k)"
    print "            if: NcMath\\State\\active && k >= 0 && k != 1201"
    print "                return: NcMath.key\\press(k)"
    keyPaint++
    next
}
END {if (editImage!=1 || enterPaint!=1 || choosePaint!=1 || drawPaint!=1 || keyPaint!=1) exit 2}
{ print }
END { if (opened!=1 || closed!=1 || pressed!=1 || painted!=1) exit 2 }
