# LMX Commander Terminal · Experimental RISC-V 64

Extract all files together into a writable directory on Linux RV64GC (LP64D).
In a terminal, run `./lmx_commander`. Press Tab to change panes, Enter to open
a directory and F10 to exit. Keep `lmx_commander.lmx` and the local SQLite
catalogue `lmx.sqlite` beside the executable.

This standalone full-profile Commander is linked statically with musl.
It has no graphical window, sound playback or remote database clients.
The experimental test uses QEMU to exercise both panes, navigate to a
directory and exit. Physical RISC-V hardware remains untested.
