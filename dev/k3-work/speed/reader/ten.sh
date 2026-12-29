# a method whose result is @[]@, its address taken, by one tool: ten.sh TOOL ; the work folder stays in /tmp
W=$(mktemp -d /tmp/k3-speed-ten.XXXX); mkdir -p $W/src/examples $W/out; ulimit -s 524288
printf '%s\n' 'Vec:' '    return: @[]@' '    create:' '        return: (copy(()))' '---' 'Probe:' '    return: int' '    run:' '        f :@ @(Vec\create)' '        return: 7' > $W/src/examples/p.lm2
printf '%s\n' 'Probe\run()' > $W/program.lm2; printf '%s\n' 'recipe:' '    program: examples' '    product: "lmx.c"' '    checks:' > $W/recipe.lm2
cd $W && "$1" $W/recipe.lm2 $W/src $W/program.lm2 $W/out > $W/o 2>&1; echo "exit $?"; grep -v "part of a graph" $W/o | tail -4 | cut -c1-200
