#!/bin/sh
# gen.sh (haiku, 2 January 2027): writes coder's twelve array-input probes beside this script, one folder per case <T><U>. T is the type of the input xs of Take:
#   M  @[]Model      I  @[]int      A  @[][3]int      R  @[]@Model
# U is the use of xs in Take: a  not used at all;  b  only length(xs);  c  passed on to Inner (Inner takes the same type and returns 0).
# A folder holds recipe.lm2 (packages: test, as in coder's sample admit_array_model), program.lm2 (Probe.run()) and test/probe.lm2 (the probe, the form of the sample:
# the group Probe with import: @layout, the groups Model, Inner and Take with their fields and methods, and the run method that calls Probe\Take\of(@xs)).
# Run: sh gen.sh   (it overwrites the twelve folders of this list; nothing else is touched).
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
for T in M I A R; do
    case $T in
        M) PTYPE='@[]Model'; NEEDMODEL=1 ;;
        I) PTYPE='@[]int'; NEEDMODEL=0 ;;
        A) PTYPE='@[][3]int'; NEEDMODEL=0 ;;
        R) PTYPE='@[]@Model'; NEEDMODEL=1 ;;
    esac
    for U in a b c; do
        D="$HERE/$T$U"
        mkdir -p "$D/test" || exit 1
        printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$D/recipe.lm2"
        printf 'Probe.run()\n' > "$D/program.lm2"
        case $U in
            a) BODY='            return: 0' ;;
            b) BODY='            return: (cast: (int) (length(xs)))' ;;
            c) BODY='            return: Probe\Inner\of(xs)' ;;
        esac
        {
            printf '# probe %s%s (haiku, 2 January 2027): coder'"'"'s array-input question. Take takes xs of type %s and uses it as %s (a: not at all;\n' "$T" "$U" "$PTYPE" "$U"
            printf '# b: only length(xs); c: passes xs on to Inner, which takes the same type and returns 0). The program is the root call Probe.run().\n'
            printf 'Probe:\n'
            printf '    import: @layout\n'
            if [ "$NEEDMODEL" = 1 ]; then printf '    Model:\n        n :int 7\n'; fi
            if [ "$U" = c ]; then printf '    Inner:\n        xs :%s\n        return: int\n        of:\n            return: 0\n' "$PTYPE"; fi
            printf '    Take:\n        xs :%s\n        return: int\n        of:\n%s\n' "$PTYPE" "$BODY"
            printf '    return: int\n'
            printf '    run:\n'
            case $T in
                M) printf '        xs :[2]Model\n' ;;
                I) printf '        xs :[2]int\n' ;;
                A) printf '        xs :[2][3]int\n' ;;
                R) printf '        m :@Model 0\n        xs :[1]@Model\n        xs[0] := m\n' ;;
            esac
            printf '        return: Probe\\Take\\of(@xs)\n'
        } > "$D/test/probe.lm2"
    done
done
echo "gen done: $(ls -d "$HERE"/[MIAR][abc] 2>/dev/null | wc -l) folders"
