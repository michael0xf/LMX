/* haiku probe (24 December 2026): the arena the printer's field test is given, once for each arena: the arena, whether it is the canonical arena of
   Types, the thread (gettid) and the process (getpid; the main thread has tid = pid). Only the copies of the C carry it; the kernel is not changed. */
static void *haiku_seen_arenas[512];
static int haiku_seen_count = 0;
static void haiku_probe_arena(KernelArena *arena, const char *where) {
    int k;
    for (k = 0; k < haiku_seen_count; k++) {
        if (haiku_seen_arenas[k] == (void *)arena) return;
    }
    if (haiku_seen_count < 512) haiku_seen_arenas[haiku_seen_count++] = (void *)arena;
    {
        KernelArena *canon = l_Types_arena_to_ref_KernelArena_canonical_f2e14f1cfcf8239c(arena);
        fprintf(stderr, "HAIKU %s arena=%p canonical=%p is_canonical=%d tid=%ld pid=%ld\n", where, (void *)arena,
                (void *)canon, (int)(arena == canon), (long)syscall(SYS_gettid), (long)getpid());
    }
}
