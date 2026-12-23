# Growing text buffers in the Thread's arena: CLOSED, not for merge (23 December)

LowerText from the current Thread's arena, release doing nothing. Generations equal, but the peak of the kernel's own translation went from **271 to 371 MiB**: nothing collects
while a translation runs, so every grown-out buffer and released text stays. Opus: the takes stay on the heap.
