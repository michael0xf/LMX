/* Execute the shipped Commander modules with the MIR generator.
   The C front end is used only by the build host. */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "mir-gen.h"

static void *libraries[5];

static void *resolve(const char *name) {
    for (unsigned i = 0; i < 5 && libraries[i]; ++i) {
        void *sym = dlsym(libraries[i], name);
        if (sym) return sym;
    }
    fprintf(stderr, "LMX: unresolved MIR import %s\n", name);
    exit(2);
}

int main(int argc, char **argv, char **envp) {
    if (argc < 4) return 2;
    const char *names[] = {"libc.so", "liblmxlibraries.so", "libSDL3.so",
                           "libncfont.so", "libnc_image.so"};
    int gui = argv[2][0] != 0;
    for (int i = 0; i < (gui ? 5 : 2); ++i) {
        libraries[i] = dlopen(names[i], RTLD_NOW);
        if (!libraries[i]) {
            fprintf(stderr, "LMX: %s\n", dlerror());
            return 2;
        }
    }
    MIR_context_t ctx = MIR_init();
    for (int i = 1; i <= 1 + gui; ++i) {
        FILE *f = fopen(argv[i], "rb");
        if (!f) { perror(argv[i]); return 2; }
        MIR_read(ctx, f);
        fclose(f);
    }
    MIR_item_t entry = NULL;
    for (MIR_module_t m = DLIST_HEAD(MIR_module_t, *MIR_get_module_list(ctx)); m;
         m = DLIST_NEXT(MIR_module_t, m)) {
        for (MIR_item_t f = DLIST_HEAD(MIR_item_t, m->items); f;
             f = DLIST_NEXT(MIR_item_t, f))
            if (f->item_type == MIR_func_item && !strcmp(f->u.func->name, "main"))
                entry = f;
        MIR_load_module(ctx, m);
    }
    if (!entry) return 2;
    MIR_gen_init(ctx);
    MIR_gen_set_optimize_level(ctx, 0);
    MIR_link(ctx, MIR_set_gen_interface, resolve);
    uint64_t (*start)(int, char **, char **) = entry->addr;
    /* entry.c exits after running Commander shutdown handlers. */
    return (int)start(argc - 3, argv + 3, envp);
}
