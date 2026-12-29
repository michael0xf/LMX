# Sourced by ../check.sh inside the disposable product directory.
test "$(uname -sm)" = 'Linux x86_64'
python3 "$here/meter/cases.py"
python3 "$here/meter/count.py" prepare
gcc $CFLAGS -O0 -mno-red-zone -S count.c
python3 "$here/meter/count.py" instrument
gcc -no-pie -o counted counted.s $LIBS
cp lmx.lmx counted.lmx
unset METER_GRAPH METER_INDEPENDENT METER_NAMED METER_COUNT
if [ "$label" = fast ]; then
    for n in 0 1000 1000 1000 1 2 128 129 300 10000; do
        METER_COUNT=$n ./counted
    done
    . "$here/fast/check.sh"
    return 0
fi
if [ "$label" = reserve ]; then
    for n in 1000 0 128 129 300 1000 1000; do
        METER_COUNT=$n ./counted
    done
    return 0
fi
if [ "$label" = detail ]; then
    python3 "$here/cost/trace.py"
    gcc -no-pie -o trace trace.s "$here/cost/dump.c" $LIBS
    cp lmx.lmx trace.lmx
    for n in 0 1 2 100 300 1000; do
        METER_COUNT="$n" ./trace >"$n.log"
        mv history.bin "$n.bin"
        cat "$n.log"
    done
    python3 "$here/cost/breakdown.py"
    python3 "$here/cost/journal.py"
    gcc $CFLAGS -O0 -o journal journal.c $LIBS
    cp lmx.lmx journal.lmx
    METER_COUNT=1000 ./journal
    return 0
fi
passes=${PASSES:-1}
[[ $passes =~ ^[1-9][0-9]*$ && $passes -gt 0 ]] || { echo "Positive PASSES required" >&2; exit 2; }
for ((pass=1; pass<=passes; pass++)); do
    for n in 10 750; do
        echo "pass=$pass plain $n"
        METER_GRAPH="$PWD/plain$n.lm2" ./counted
        echo "pass=$pass independent $n"
        METER_GRAPH="$PWD/ind$n.lm2" METER_INDEPENDENT=1 ./counted
        echo "pass=$pass named $n"
        METER_GRAPH="$PWD/named$n.lm2" METER_NAMED=1 ./counted
    done
    for n in 0 1000; do
        echo "pass=$pass resize $n"
        METER_COUNT=$n ./counted
    done
done
