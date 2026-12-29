# Sourced from meter/run.sh in a disposable build directory.
python3 "$here/fast/pages.py" lmx.c pages.c
gcc $CFLAGS -O0 -o pages pages.c $LIBS
cp lmx.lmx pages.lmx
./pages
python3 "$here/fast/outer.py" lmx.c probe.c
gcc $CFLAGS -O0 -o probe probe.c $LIBS
cp lmx.lmx probe.lmx
for n in 1 2 128 129 1000; do
    for mode in plain outer; do
        METER_COUNT=$n PROBE_MODE=$mode ./probe
    done
done
for n in 100 1000; do
    for mode in inner nested keep; do
        METER_COUNT=$n PROBE_MODE=$mode ./probe
    done
done
