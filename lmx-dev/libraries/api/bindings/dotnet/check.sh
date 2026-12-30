#!/bin/sh
# Linux. The optional second argument names a trusted test module.
set -eu
sdk=$(cd "$1" && pwd)
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LMX_LIBRARY="$sdk/liblmx.so"
mkdir -p "$tmp/Lmx" "$tmp/CSharp" "$tmp/VisualBasic"
cp Lmx/*.cs Lmx/*.csproj "$tmp/Lmx"
cp CSharp/*.cs CSharp/*.csproj "$tmp/CSharp"
cp VisualBasic/*.vb VisualBasic/*.vbproj "$tmp/VisualBasic"
cp Example.ps1 "$tmp"
cd "$tmp"
dotnet build CSharp -p:RestoreSources="$tmp" -p:NuGetAudit=false
dotnet build VisualBasic -p:RestoreSources="$tmp" -p:NuGetAudit=false
dotnet run --project CSharp --no-build -- 7200000 ${2:+"$2"}
dotnet run --project VisualBasic --no-build -- 7200000
pwsh -NoProfile -File ./Example.ps1 7200000
