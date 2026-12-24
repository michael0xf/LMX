# Before the seal (over main): walk_text.lm2 binds only the plain copy (no rebind of a kernel address: the check says 0);
# tests/refused_kernel_write.lm2 is refused by the tool, exit 11. Its row for tools/lmx_dev/acceptance_cases.tsv:
# refused_kernel_write	refused_kernel_write.lm2	WriteKernel\run	11	a place of the kernel is immutable: a program that writes it is refused
