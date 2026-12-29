# bytes_probe.gdb (helper, 29 December 2026): the start of the 233 tool, stopped at lmx.c:15099, where bytes_probe.probe() measures one continued append.
set pagination off
set confirm off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost")
python import bytes_probe
break lmx.c:15099
commands
silent
python bytes_probe.probe()
kill
quit
end
run
