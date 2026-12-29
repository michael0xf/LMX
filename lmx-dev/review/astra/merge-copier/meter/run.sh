# Sourced by ../check.sh inside the disposable product directory.
test "$(uname -sm)" = 'Linux x86_64'
python3 "$here/meter/cases.py"
python3 "$here/meter/count.py" prepare
gcc $CFLAGS -O0 -mno-red-zone -S count.c
python3 "$here/meter/count.py" instrument
gcc -no-pie -o counted counted.s $LIBS
cp lmx.lmx counted.lmx
unset METER_GRAPH METER_INDEPENDENT METER_NAMED METER_COUNT
for ((pass=1; pass<=${PASSES:-1}; pass++)); do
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
