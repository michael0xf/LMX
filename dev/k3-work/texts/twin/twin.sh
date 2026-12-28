# twin.sh TOOL PROGRAM.lm2 PATH OUT: PROGRAM asked of the INTERPRETER. TOOL is a kernel's tool (the file lmx), PATH the method without inputs that answers (Probe\run), OUT an empty or
# absent folder for the build, which the caller deletes. The program gets driver.lm2 at its end: the method is called by a letter alone, so the interpreter runs it, and its value is the exit
# of the product (mod 256; 126 no answer came; a refusal is told by words). LMX_TWIN_LIBRARY: the folder of a library to lie beside the sources as lmx_library
[ $# -eq 4 ] || { echo "twin.sh TOOL PROGRAM.lm2 PATH OUT"; exit 2; }
here=$(cd "$(dirname "$0")" && pwd); tool=$1; program=$2; path=$3; out=$4; name=$(basename "$program" .lm2)
[ ! -e "$out" ] || [ -z "$(ls -A "$out")" ] || { echo "$name: $out is not empty"; exit 2; }
case $path in *'\\'*) echo "$name: the path $path has a doubled backslash"; exit 2 ;; esac
mkdir -p "$out/src" "$out/p" || exit 2
# the closing line of the text would make the driver's lines part of what it closes
{ grep -v '^end:' "$program"; LMX_TWIN_PATH=$path perl -pe 's/Probe\\run/$ENV{LMX_TWIN_PATH}/g' "$here/driver.lm2"; } > "$out/src/program.lm2"
[ -z "$LMX_TWIN_LIBRARY" ] || cp -R "$LMX_TWIN_LIBRARY" "$out/src/lmx_library" || exit 2
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$out/src/recipe.lm2"
"$tool" "$out/src/recipe.lm2" "$out/src" "$out/src/program.lm2" "$out/p" > "$out/log" 2>&1 < /dev/null || { echo "$name: refused $(grep -v 'every method\|kernel of the graph\|another kernel' "$out/log" | tail -3 | tr '\n' ';' | cut -c1-300)"; exit 1; }
cd "$out/p" && clang -std=gnu99 -O0 -w -o lmx lmx.c -lpthread -lm > ../cc 2>&1 || { echo "$name: C $(head -3 ../cc | tr '\n' ' ' | cut -c1-300)"; exit 1; }
perl -e 'alarm 60; exec @ARGV' ./lmx > ../out 2>&1 < /dev/null; echo "$name: exit $? $(tail -2 ../out | tr '\n' ' ' | cut -c1-300)"
