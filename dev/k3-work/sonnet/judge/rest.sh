# rest.sh TOOLFOLDER: the resident memory of a tool that is started with no words, while it holds its graph: at its first write (the line that says what it was
# given), when the start is done and nothing is released yet; VmHWM is the peak up to then. TOOLFOLDER holds lmx and lmx.lmx. WSL, through tools/lmx_dev/room_wsl.sh
G=$1; P=/tmp/k3-rest-$$; mkdir -p $P/bin $P/src $P/out; cp "$G/lmx" "$G/lmx.lmx" $P/bin/; ulimit -s 524288
(cd $P/out && echo "at rest after the start: $(gdb -q -batch -ex 'catch syscall write' -ex run -ex 'python import gdb; print("".join(l for l in open("/proc/%d/status" % gdb.selected_inferior().pid) if l.startswith(("VmRSS", "VmHWM"))).replace("\n", " "))' -ex kill --args $P/bin/lmx 2>/dev/null | grep -a "VmHWM\|VmRSS" | tail -1)")
rm -rf "${P:?}"
