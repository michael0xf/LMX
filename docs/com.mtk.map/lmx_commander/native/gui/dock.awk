# Bind the SDL session view at the existing window's paint and input boundaries.
$0 ~ /^    [a-zA-Z]+:$/ { section=$1 }
section=="surface:" && $1=="NcKeyPanel\\control\\update()" {
    print "            dockFrame\\update()"
    state++
}
section=="surface:" && $0=="                        result :int panel\\paint(p (i = State\\side))" {
    print "                        if: p\\terminalId != 0"
    print "                            dock\\paint(p)"
    print "                        else:"
    print "    " $0
    pane++
    next
}
section=="surface:" && $1=="focused" {
    print "            if: State\\shown && State\\active > 0 && State\\popup = 0 && State\\inputMode = 0"
    print "                NcConsole\\cursor\\finish(dockCaret\\y dockCaret\\x)"
    print "                return: 1"
    caret++
}
section=="event:" && $0=="            if: k = 1201" {
    print "            if: dockInput\\handle(k)"
    print "                return: 1"
    input++
}
{print}
END {if (state!=1 || pane!=1 || caret!=1 || input!=1) exit 2}
