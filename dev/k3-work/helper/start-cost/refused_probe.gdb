# refused_probe.gdb (helper, 29 December 2026): the judge's patched 233 tool stopped at the program's remainder append (line @LINE@, filled in by refused_run.sh),
# where refused_probe.probe() appends the refused text once and reports. Run with LM_GAPS=1 in the environment.
set pagination off
set confirm off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/start-cost")
python import refused_probe
break lmx.c:@LINE@
commands
silent
python refused_probe.probe()
kill
quit
end
run
