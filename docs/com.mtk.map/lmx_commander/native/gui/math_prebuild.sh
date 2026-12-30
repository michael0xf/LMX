#!/bin/sh
# Compile the same scripts the GUI opens for editing. Only unchanged example
# documents can take this shortcut. Edited documents run in the interpreter.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
src=$1
examples='parabola harmonograph lorenz sunflower clifford bifurcation spiral chladni'

# The same indices select the editable UTF-8 sources and their compiled
# methods. Keep all bytes including comments, indentation and final newline.
{
    for example in $examples; do
        test -s "$here/math/$example.lmx"
        printf 'static const unsigned char nc_example_%s[] = {\n' "$example"
        od -An -v -tu1 "$here/math/$example.lmx" | awk '{for(i=1;i<=NF;i++)printf "%s,",$i;print ""}'
        echo '0};'
    done
    echo 'static const unsigned char *const nc_examples[] = {'
    for example in $examples; do
        printf '    nc_example_%s,\n' "$example"
    done
    echo '};'
} > "$src/../../math_examples.h"

{
    echo 'NcMathExamples:'
    for example in $examples; do
        printf '    %s:\n' "$example"
        # L2 ends a method at an empty line. It also needs the owner on
        # unqualified scalar calls that L3 resolves through import: @Plot.
        sed -E '/^[[:space:]]*$/d
                s/(^|[[:space:]()])(sin|cos|exp|sqrt|floor)\(/\1Plot\\\2(/g
                s/^/        /' "$here/math/$example.lmx"
    done
    echo '    select:'
    echo '        demo :int'
    echo '        draw:'
    i=0
    for example in $examples; do
        printf '            if: demo = %s\n' "$i"
        printf '                NcMathExamples\\%s()\n' "$example"
        i=$((i + 1))
    done
} > "$src/math_examples.lm2"
