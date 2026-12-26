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
{ print }
END { if (opened!=1 || closed!=1 || pressed!=1 || painted!=1) exit 2 }
