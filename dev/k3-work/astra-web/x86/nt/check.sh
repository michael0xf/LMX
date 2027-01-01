#!/bin/sh
# Early detection of ABI regressions, not a substitute for an NT boot.
set -eu
[ "$#" = 2 ] || { echo 'usage: check.sh LMX_EXE gui|terminal|console|adapter' >&2; exit 2; }
case $2 in
    gui) subsystem=00000002 ;;
    terminal|console|adapter) subsystem=00000003 ;;
    *) exit 2 ;;
esac
export LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
"${OBJDUMP:-objdump}" -p "$1" | awk -v target="$2" -v subsystem="$subsystem" '
NR==FNR {reviewed[tolower($1),$2]=1; next}
/file format pei-i386$/ {arch=1}
$1=="MajorOSystemVersion" && $2==4 {os=1}
$1=="MinorOSystemVersion" && $2==0 {osmin=1}
$1=="MajorSubsystemVersion" && $2==4 {major=1}
$1=="MinorSubsystemVersion" && $2==0 {minor=1}
$1=="Subsystem" && $2==subsystem {kind=1}
$1=="SizeOfStackReserve" && $2=="00800000" {stack=1}
$1=="DLL" && $2=="Name:" {
    dll=tolower($3)
    if (dll!="kernel32.dll" && dll!="msvcrt.dll" && !(subsystem==2 && (dll=="gdi32.dll" || dll=="user32.dll"))) {
        print "unexpected DLL: " dll >"/dev/stderr"; bad=1
    }
    seen[dll]=1
}
NF==0 {dll=""}
dll!="" && $1~/^[0-9a-f]+$/ {
    adapter_crt=(target=="adapter" && dll=="msvcrt.dll" && $NF~/^(fopen|fgets|feof|ferror|strstr)$/)
    if (!reviewed[dll,$NF] && !adapter_crt) {
        print "unreviewed NT import: " dll " " $NF >"/dev/stderr"; bad=1
    }
    imports++
}
$NF=="CreateThread" {carrier=1}
$NF=="TlsAlloc" {tls=1}
$NF=="WaitForSingleObject" {waiter=1}
$NF=="SetEvent" {wake=1}
$NF=="ReadConsoleInputW" {input=1}
$NF=="WriteConsoleOutputW" {output=1}
$NF=="TextOutW" {text=1}
END {
    if (bad || !imports || !arch || !os || !osmin || !major || !minor || !kind || !stack) exit 1
    if (target=="adapter") {
        print "PE32 x86 NT 4.0 console adapter, " imports " imports: OK"
        exit 0
    }
    if (!carrier || !tls || !waiter || !wake) exit 1
    if (target=="terminal" && (!input || !output)) exit 1
    if (subsystem==2 && (!seen["user32.dll"] || !seen["gdi32.dll"] || !text)) exit 1
    print "PE32 x86, subsystem " subsystem ", NT 4.0 header, " imports " imports, Win32 threads/events/TLS: OK"
}' "$here/imports.txt" -
