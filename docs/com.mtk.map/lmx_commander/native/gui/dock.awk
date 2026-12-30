# Bind the SDL session view at the existing window's paint and input boundaries.
$0 ~ /^    [a-zA-Z]+:$/ { section=$1 }
section=="surface:" && $1=="NcKeyPanel\\control\\update()" {
    print "            dockFrame\\update()"
    state++
}
section=="surface:" && $0=="                        result :int panel\\paint(p (i = State\\side))" {
    print "                        NcNav\\pane\\prepare(p)"
    print "                        if: p\\terminalId != 0"
    print "                            dock\\paint(p)"
    print "                        else:"
    print "    " $0
    pane++
    next
}
section=="surface:" && $1=="NcKeyPanel\\panel\\toggle(p)" {
    print
    print "                        NcNav\\pane\\paint(p)"
    next
}
section=="surface:" && $1=="NcDesk\\frame\\prepare(q)" {
    print
    print "                    NcNav\\pane\\prepare(q)"
    next
}
section=="surface:" && $1=="shown" {
    print
    print "                            NcNav\\pane\\paint(q)"
    next
}
section=="surface:" && $1=="NcConsole\\frame\\begin()" {
    print
    print "            NcNav\\screen\\begin()"
    next
}
section=="event:" && $1=="k" && $3=="NcKeyPanel\\route\\input(k)" {
    print
    print "            k := NcNav\\event\\route(k)"
    nav++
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
END {if (nav!=1 || state!=1 || pane!=1 || caret!=1 || input!=1) exit 2}
