# Bind the SDL session view at the existing window's paint and input boundaries.
$0 ~ /^    [a-zA-Z]+:$/ { section=$1 }
section=="State:" && $1=="active" {
    print "        dockId :int 0"
    print "        dockSide :int 0"
    state++
}
section=="console:" && $0=="                while: y < h" {
    print "                NcConsole\\line\\put(0 (w - 5) 5 c.NC_KEY_BUTTON \"[Kbd]\")"
}
section=="console:" && $1=="offset" && $2==":int" {
    print
    print "            if: NcNav\\State\\logOffset > offset"
    print "                NcNav\\State\\logOffset := offset"
    print "            if: NcNav\\State\\logOffset > 0"
    print "                offset -= NcNav\\State\\logOffset"
    next
}
section=="console:" && $0=="            if: id > 0" {
    print
    print "                resized :int NcSessions\\viewport\\fit(id h w)"
    full++
    next
}
section=="surface:" && $0=="                        result :int panel\\paint(p (i = State\\side))" {
    print "                        NcNav\\pane\\prepare(p)"
    print "                        if: State\\dockId > 0 && State\\dockSide = i"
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
section=="surface:" && $1=="q\\h" {
    print
    print "                    NcNav\\pane\\prepare(q)"
    next
}
section=="surface:" && $1=="shown" {
    print
    print "                    NcNav\\pane\\paint(q)"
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
    print "            if: State\\dockId > 0 && State\\side = State\\dockSide"
    print "                NcConsole\\cursor\\finish(State\\caretY State\\caretX)"
    print "                return: 1"
    caret++
}
section=="event:" && $0=="            if: k = 1201" {
    print "            if: State\\dockId > 0 || State\\active > 0"
    print "                if: dockInput\\handle(k)"
    print "                    return: 1"
    input++
}
$0=="                if: NcSessions\\tick\\pump()" {
    print
    print "                    if: State\\dockId > 0 && NcSessions\\job\\alive(State\\dockId) = 0"
    print "                        State\\dockId := 0"
    pump++
    next
}
{print}
END {if (nav!=1 || state!=1 || full!=1 || pane!=1 || caret!=1 || input!=1 || pump!=1) exit 2}
