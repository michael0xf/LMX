"""Adapt the hash-checked gb C99 view to DJGPP and the DOS scheduler."""
from pathlib import Path

path = Path('generated/gb.h')
src = path.read_text()


def change(before, after):
    global src
    if before not in src:
        raise ValueError('Unexpected gb source: ' + before)
    src = src.replace(before, after)


def region(begin, end, replacement):
    global src
    start = src.index(begin)
    stop = src.index(end, start)
    src = src[:start] + replacement + src[stop:]


change('#error This UNIX operating system is not supported', '#define GB_SYSTEM_DOS 1')
change('#include <sys/sendfile.h>', '#include <malloc.h>\n#include <stdio.h>\n#include <limits.h>')
change('#include <xmmintrin.h>', '#include <sched.h>')
change('#elif defined(GB_SYSTEM_LINUX)\ntypedef struct gbAffinity',
       '#elif defined(GB_SYSTEM_DOS)\ntypedef struct gbAffinity')
change('posix_memalign(&ptr, alignment, size);\n\n\t\tif (flags & gbAllocatorFlag_ClearToZero)',
       'ptr = memalign(alignment, size);\n\n\t\tif (ptr && (flags & gbAllocatorFlag_ClearToZero))')
change('#elif defined(GB_CPU_X86)\n\ngb_inline i32  gb_atomic32_load (gbAtomic32 const volatile *a)      { return a->value;  }',
       '#elif defined(GB_CPU_X86)\n/* No thread switches inside these operations. */')
# CMPXCHG8B, XADD, RDTSC and SSE fences do not exist on a 386. As in
# threads.c, this object is built without scheduler checkpoints.
ops = []
for width in (32, 64):
    t, a, fn = f'i{width}', f'gbAtomic{width}', f'gb_atomic{width}'
    ops.append(f'''
{t} {fn}_load(const volatile {a} *a) {{ return a->value; }}
void {fn}_store(volatile {a} *a, {t} x) {{ a->value = x; }}
{t} {fn}_compare_exchange(volatile {a} *a, {t} x, {t} y) {{
    {t} old = a->value;
    if (old == x) a->value = y;
    return old;
}}
''')
    for suffix, expression in [
            ('exchanged', 'x'), ('fetch_add', f'(u{width})old + (u{width})x'),
            ('fetch_or', 'old | x'), ('fetch_and', 'old & x')]:
        ops.append(f'''{t} {fn}_{suffix}(volatile {a} *a, {t} x) {{
    {t} old = a->value;
    a->value = {expression};
    return old;
}}
''')
region('/* No thread switches inside these operations. */',
       '#else\n#error TODO(bill): Implement Atomics for this CPU', ''.join(ops))
change('_compare_exchange(a, 1, 0)', '_compare_exchange(a, 0, 1)')
change('_mm_pause();', 'sched_yield();')
for kind in ('m', 's', 'l'):
    change('_mm_' + kind + 'fence();', '__asm__ volatile ("" ::: "memory");')
change('__asm__("mov %%gs:0x08,%0" : "=r"(thread_id));', 'thread_id = (u32)pthread_self();')
change('if (t->is_running) gb_thread_join(t);', 'if (t->posix_handle) gb_thread_join(t);')
change('if (!t->is_running) return;', 'if (!t->posix_handle) return;')
change('pthread_create(&t->posix_handle, &attr, gb__thread_proc, t);',
       '''if (pthread_create(&t->posix_handle, &attr, gb__thread_proc, t)) {
            t->is_running = false;
            t->posix_handle = NULL;
            pthread_attr_destroy(&attr);
            return;
        }''')
change('#elif defined(GB_SYSTEM_LINUX)\n// IMPORTANT TODO(bill): This gbAffinity',
       '''#elif defined(GB_SYSTEM_DOS)
void gb_affinity_init(gbAffinity *a) { *a = (gbAffinity){1,1,1,1}; }
void gb_affinity_destroy(gbAffinity *a) { *a = (gbAffinity){0}; }
b32 gb_affinity_set(gbAffinity *a, isize core, isize thread) {
    return a->core_count == 1 && core == 0 && thread == 0;
}
isize gb_affinity_thread_count_for_core(gbAffinity *a, isize core) {
    return core == 0 ? a->threads_per_core : 0;
}
#elif defined(GB_SYSTEM_LINUX)
// IMPORTANT TODO(bill): This gbAffinity''')
region('#ifndef MAP_ANONYMOUS', '\n#endif\n\n\n\n\n', '''
/* Page-aligned process storage from DJGPP's DPMI heap. No file mappings. */
gbVirtualMemory gb_vm_alloc(void *addr, isize size) {
    void *p = size > 0 ? memalign(getpagesize(), size) : NULL;
    (void)addr;
    if (p) gb_zero_size(p, size);
    return gb_virtual_memory(p, p ? size : 0);
}
b32 gb_vm_free(gbVirtualMemory vm) {
    free(vm.data);
    return true;
}
gbVirtualMemory gb_vm_trim(gbVirtualMemory vm, isize lead, isize size) {
    if (!vm.data || lead < 0 || size <= 0 || size > vm.size || lead > vm.size - size)
        return gb_virtual_memory(NULL, 0);
    gbVirtualMemory next = gb_vm_alloc(NULL, size);
    if (next.data) {
        gb_memcopy(next.data, (u8 *)vm.data + lead, size);
        gb_vm_free(vm);
    }
    return next;
}
b32 gb_vm_purge(gbVirtualMemory vm) {
    if (!vm.data) return false;
    gb_zero_size(vm.data, vm.size);
    return true;
}
isize gb_virtual_memory_page_size(isize *alignment) {
    isize page = getpagesize();
    if (alignment) *alignment = page;
    return page;
}
''')
change('i64 res = lseek64(fd.i, offset, whence);',
       'if (offset > LONG_MAX || offset < LONG_MIN) return false;\n        i64 res = lseek(fd.i, offset, whence);')
change('isize res = pread(fd.i, buffer, size, offset);', '''if (offset < 0 || offset > LONG_MAX) return false;
        off_t at = lseek(fd.i, 0, SEEK_CUR);
        if (at < 0 || lseek(fd.i, offset, SEEK_SET) < 0) return false;
        isize res = read(fd.i, buffer, size);
        if (lseek(fd.i, at, SEEK_SET) < 0) return false;''')
change('res = pwrite(cast(int)fd.i, buffer, size, offset);',
       'if (offset < 0 || offset > LONG_MAX) return false;\n            res = pwrite(cast(int)fd.i, buffer, size, offset);')
change('open(filename, os_mode,', 'open(filename, os_mode | O_BINARY,')
region('isize size;\n\tint existing_fd = open(existing_filename,',
       '\n#endif\n}', '''int in = open(existing_filename, O_RDONLY | O_BINARY);
    if (in < 0) return false;
    int out = open(new_filename, O_WRONLY | O_CREAT | O_BINARY |
                   (fail_if_exists ? O_EXCL : O_TRUNC), 0666);
    if (out < 0) { close(in); return false; }
    char block[4096];
    int n;
    while ((n = read(in, block, sizeof block)) > 0)
        if (write(out, block, n) != n) { n = -1; break; }
    close(in);
    return close(out) == 0 && n == 0;''')
change('if (link(existing_filename, new_filename) == 0) {\n\t\treturn unlink(existing_filename) != -1;\n\t}\n\treturn false;',
       'return rename(existing_filename, new_filename) == 0;')
region('#elif defined(__i386__)\n\tgb_inline u64 gb_rdtsc',
       '#elif defined(__x86_64__)', '''#elif defined(__DJGPP__)
    gb_inline u64 gb_rdtsc(void) { return (u64)uclock(); }
''')
path.write_text(src)
