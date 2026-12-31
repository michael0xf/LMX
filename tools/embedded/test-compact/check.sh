#!/usr/bin/env bash
# Linux. Test an extracted Compact ABI 1 release without modifying its files.
# bash check.sh /absolute/path/to/LMX-Embedded [language ...]
set -euo pipefail
kit=$(realpath "${1:?expected an extracted Linux Compact SDK}")
shift
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$kit"/{lmx,bindings,fortran,liblmx.so,lmx.h,lmx_loader.h,lmx_module.h,exports.txt,example.c,check} "$tmp"
if [[ -d $kit/pascal ]]; then cp -R "$kit/pascal" "$tmp"; fi
cd "$tmp"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$tmp LMX_APP_DIR=$tmp/profile
export LMX_LIBRARY=$tmp/liblmx.so LD_LIBRARY_PATH="$tmp${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
mkdir "$LMX_APP_DIR"
sha256sum liblmx.so
python3 -B bindings/check_abi.py
./check

# Exercise the same document transformation through each public host API.
probe() (
    set -e
    case "$1" in
    c)
        sed -e 's/count: 0/pages: 41/' -e 's/"count"/"pages"/g' example.c > pages.c
        cc -std=c99 pages.c -L. -llmx -o run
        ./run ;;
    cpp)
        cat > pages.cpp <<'CPP'
#include "bindings/cpp/lmx.hpp"
#include <iostream>
int main() {
    lmx::context c;
    auto d = c.read("pages: 41\n");
    d.put("pages", d.get("pages").as_long() + 1);
    std::cout << d.dumps() << "\n";
}
CPP
        c++ -std=c++11 pages.cpp -I. -L. -llmx -o run
        ./run ;;
    pascal)
        sed -e 's/count/pages/g' -e 's/Free Pascal ABI 1 OK, //' pascal/checkpas.pas > pages.pas
        fpc -Fupascal -Fl. -FE. pages.pas >&2
        ./pages ;;
    fortran)
        sed -e 's/count: 0/pages: 41/' -e "s/'count'/'pages'/g" -e "s/'count: '/'pages: '/" \
            -e 's/n \/= 1_c_long/n \/= 42_c_long/' fortran/example.f90 > pages.f90
        gfortran -std=f2008 fortran/lmx.f90 pages.f90 -L. -llmx -o run
        ./run ;;
    python)
        python3 -B - <<'PY'
import lmx, os
with lmx.Context(os.environ["LMX_LIBRARY"]) as c:
    doc = c.read("pages: 41\n")
    doc["pages"] = doc["pages"] + 1
    print(doc.dumps())
PY
        ;;
    julia)
        cd bindings/julia
        julia --startup-file=no -e '
include("LMX.jl")
LMX.with_context() do c
    doc = LMX.read(c, "pages: 41\n")
    LMX.put_long!(doc, "pages", LMX.as_long(LMX.lookup(doc, "pages")) + 1)
    println(LMX.dumps(doc))
end' ;;
    ruby)
        cd bindings/ruby
        "${RUBY:-ruby}" -e '
require "./lmx"
LMX::Context.open do |c|
    d = c.read("pages: 41\n")
    d.put_long("pages", d.get("pages").as_long + 1)
    puts d.dumps
end' ;;
    php)
        cd bindings/php
        "${PHP:-php}" -d ffi.enable=true -r '
require "Lmx.php";
$c = new LMX\Context();
try {
    $d = $c->read("pages: 41\n");
    $d->putLong("pages", $d->get("pages")->asLong() + 1);
    echo $d->dumps(), "\n";
} finally { $c->close(); }' ;;
    luajit)
        cd bindings/luajit
        luajit -e '
require("lmx").with_context(function(c)
    local d = c:read("pages: 41\n")
    d:put_long("pages", d:get("pages"):as_long() + 1)
    print(d:dumps())
end)' ;;
    javascript|typescript)
        cd bindings/node
        export NODE_PATH=${LMX_NODE_MODULES:-$kit/bindings/node/node_modules}
        cat > pages.js <<'JS'
const { Context } = require('./index');
const c = new Context();
try {
    const doc = c.read('pages: 41\n');
    doc.putLong('pages', BigInt(doc.get('pages').asLong()) + 1n);
    console.log(doc.dumps());
} finally { c.close(); }
JS
        if [[ $1 == typescript ]]; then
            sed "1c import { Context } from './index';" pages.js > pages.ts
            rm pages.js
            "$NODE_PATH/.bin/tsc" --strict --target es2022 --module node16 \
                --typeRoots "$NODE_PATH/@types" --types node pages.ts
        fi
        node pages.js ;;
    go)
        cd bindings/go
        mkdir pages
        cat > pages/main.go <<'GO'
package main
import (
    "fmt"
    lmx "github.com/michael0xf/LMX/lmx-dev/libraries/api/bindings/go"
)
func must[T any](v T, err error) T { if err != nil { panic(err) }; return v }
func main() {
    c := must(lmx.Open())
    defer c.Close()
    d := must(c.Read("pages: 41\n"))
    defer d.Close()
    n := must(d.Get("pages"))
    defer n.Close()
    if err := d.PutLong("pages", must(n.AsLong()) + 1); err != nil { panic(err) }
    fmt.Println(must(d.Dump()))
}
GO
        CGO_ENABLED=1 CGO_CFLAGS="-I$tmp" CGO_LDFLAGS="-L$tmp" go run ./pages ;;
    rust)
        rustc --edition 2021 --crate-type rlib --crate-name lmx bindings/rust/src/lib.rs -o libhost.rlib
        cat > pages.rs <<'RS'
fn main() {
    let c = lmx::Context::open().unwrap();
    let d = c.read("pages: 41\n").unwrap();
    let n = d.get("pages").unwrap().as_long().unwrap();
    d.put_long("pages", n + 1).unwrap();
    println!("{}", d.dump().unwrap());
}
RS
        rustc --edition 2021 --extern lmx=libhost.rlib pages.rs -L native=. -l lmx -o run
        ./run ;;
    zig)
        cd bindings/zig
        cat > pages.zig <<'ZIG'
const lmx = @import("lmx.zig");
const std = @import("std");
pub fn main() !void {
    var c = try lmx.Context.open();
    defer c.close() catch @panic("busy");
    var d = try c.read("pages: 41\n");
    defer d.release();
    var n = try d.get("pages");
    defer n.release();
    try d.putLong("pages", try n.asLong() + 1);
    const out = try d.dump(std.heap.page_allocator);
    defer std.heap.page_allocator.free(out);
    try std.fs.File.stdout().writeAll(out);
}
ZIG
        zig run pages.zig -lc -I "$tmp" -L "$tmp" -llmx ;;
    java|kotlin)
        cd bindings/jvm
        : "${JNA_JAR:?set JNA_JAR to the absolute path of jna-5.17.0.jar}"
        mkdir -p classes
        cat > Pages.java <<'JAVA'
import lmx.Lmx;
class Pages {
    public static void main(String[] args) {
        try (Lmx c = new Lmx(); Lmx.Value d = c.read("pages: 41\n");
             Lmx.Value n = d.get("pages")) {
            d.putLong("pages", n.asLong() + 1);
            System.out.println(d.dumps());
        }
    }
}
JAVA
        java com.sun.tools.javac.Main -cp "$JNA_JAR" -d classes src/lmx/*.java Pages.java
        if [[ $1 == java ]]; then
            java -cp "classes:$JNA_JAR" Pages
        else
            cat > Pages.kt <<'KOT'
import lmx.Lmx
fun main() {
    Lmx().use { c ->
        c.read("pages: 41\n").use { doc ->
            doc.get("pages").use { doc.putLong("pages", it.asLong() + 1) }
            println(doc.dumps())
        }
    }
}
KOT
            kotlinc Pages.kt -cp "classes:$JNA_JAR" -d kotlinclasses
            if [[ -n ${KOTLIN_STDLIB:-} ]]; then
                java -cp "classes:kotlinclasses:$JNA_JAR:$KOTLIN_STDLIB" PagesKt
            else
                kotlin -cp "classes:kotlinclasses:$JNA_JAR" PagesKt
            fi
        fi ;;
    csharp|vb|powershell)
        cd bindings/dotnet
        export DOTNET_NOLOGO=1 DOTNET_CLI_TELEMETRY_OPTOUT=1
        case "$1" in
        csharp)
            project=CSharp
            cat > CSharp/Program.cs <<'CS'
using Lmx;
using var c = new Context();
using var doc = c.Read("pages: 41\n");
using var n = doc.Get("pages");
doc.PutLong("pages", n.AsLong() + 1);
System.Console.WriteLine(doc.Dumps());
CS
            ;;
        vb)
            project=VisualBasic
            cat > VisualBasic/Program.vb <<'VB'
Option Strict On
Imports Lmx
Module Program
    Sub Main()
        Using c As New Context()
            Using d = c.Read("pages: 41" & vbLf)
                Using n = d.Get("pages")
                    d.PutLong("pages", n.AsLong() + 1)
                    Console.WriteLine(d.Dumps())
                End Using
            End Using
        End Using
    End Sub
End Module
VB
            ;;
        powershell)
            project=Lmx
            cat > Pages.ps1 <<'PS'
$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Lmx/bin/Debug/net8.0/Lmx.Managed.dll')
$c = [Lmx.Context]::new()
try {
    $doc = $c.Read("pages: 41" + [char]10)
    $doc.PutLong('pages', $doc.Get('pages').AsLong() + 1)
    Write-Output $doc.Dumps()
} finally { $c.Dispose() }
PS
            ;;
        esac
        dotnet build "$project" --disable-build-servers -p:RestoreSources="$tmp" -p:NuGetAudit=false >&2
        if [[ $1 == powershell ]]; then
            pwsh -NoProfile -File Pages.ps1
        else
            dotnet run --project "$project" --no-build
        fi ;;
    dart)
        cd bindings/dart
        if [[ -n ${DART_FFI_PATH:-} ]]; then
            printf 'dependency_overrides:\n  ffi:\n    path: "%s"\n' "$DART_FFI_PATH" > pubspec_overrides.yaml
            dart pub get --offline >&2
        else
            dart pub get >&2
        fi
        cat > pages.dart <<'DART'
import 'package:lmx_embedded/lmx.dart';
void main(List<String> args) {
    Context.use(args.single, (c) {
        final d = c.read('pages: 41\n');
        d.putLong('pages', d.get('pages').asLong() + 1);
        print(d.dumps());
    });
}
DART
        dart pages.dart "$LMX_LIBRARY" ;;
    swift)
        cd bindings/swift
        cat > main.swift <<'SWIFT'
let context = try Context()
let doc = try context.read("pages: 41\n")
try doc.putLong("pages", doc.get("pages").asLong() + 1)
print(try doc.dump())
doc.release()
try context.close()
SWIFT
        swiftc -I . -Xcc -I"$tmp" -L "$tmp" -llmx LMX.swift main.swift -o run
        ./run ;;
    *) echo "Unknown language $1" >&2; exit 2 ;;
    esac
)
if (($# == 0)); then
    set -- c cpp pascal fortran python ruby php luajit javascript typescript julia zig go rust java kotlin csharp vb powershell dart swift
fi
for name in "$@"; do
    value=$(probe "$name")
    [[ "$value" == 'pages: 42' ]] || { echo "Unexpected $name result $value" >&2; exit 1; }
    echo "PASS $name ($value)"
done
