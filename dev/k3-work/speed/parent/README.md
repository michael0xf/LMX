# How often a parent header is stored, and how deep a cycle check would walk (speed, 25 December)

`walk.py`, `run.sh KERNEL3` (in WSL): one translation by the tool that stands (d68226d63), every `->parent =` store of its
C counted (35 sites). Input in204's kernel: 3 586 902 stores, walk from the new parent to 0: 0.68 steps mean, 3 max. A
check with «no cells yet, no walk» skips 2 932 191 (82 %): 654 711 walks, 714 507 steps. Nothing changed in the kernel.
