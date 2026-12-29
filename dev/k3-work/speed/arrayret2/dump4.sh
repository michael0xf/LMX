# a copy of the tool that writes the unit's declarations and methods texts: dump4.sh TOOLFOLDER
W=/tmp/k3-speed-ar3-tool4; rm -rf "${W:?}" /tmp/k3-speed-ar3-unit.txt; mkdir -p $W; cp $1/lmx.c $1/lmx.build $W/; [ -f $1/lmx.lmx ] && cp $1/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static [^\n;]*\bl_Translator_arena_made_declarations_metho[A-Za-z0-9_]*\([^\n;]*\)\n\{\n", s, re.M)
s = s[:m.end()] + '{ FILE *df = fopen("/tmp/k3-speed-ar3-unit.txt", "a"); if (df) { fputs("== declarations\\n", df); fwrite(declarations->bytes, 1, declarations->used, df); fputs("\\n== methods\\n", df); fwrite(methods->bytes, 1, methods->used, df); fclose(df); } }\n' + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm && echo built
