/* Android Compact: one sequential entry point shared by the CLI and JNI. */
#include "lmx.h"
#include "lmx_loader.h"
#include <stdio.h>
#include <string.h>

static int check_data(void)
{
    static const char input[] = "count: 0\n";
    lmx_ctx *ctx;
    lmx_val *doc, *field = NULL;
    long count;
    int ok;

    if (lmx_abi() != LMX_ABI_1) return 1;
    ctx = lmx_open(LMX_ABI_1);
    if (!ctx) return 1;
    doc = lmx_read(ctx, input, sizeof input - 1);
    if (doc) field = lmx_get(doc, "count");
    ok = field && lmx_as_long(field, &count) == LMX_OK && count == 0;
    lmx_release(field);
    lmx_release(doc);
    return lmx_close(ctx) != LMX_OK || !ok;
}

static int usage(FILE *out)
{
    fputs("lmx check\n"
          "lmx about\n"
          "lmx install list [--from DIR] [--online] [--yes]\n"
          "lmx install add NAME VERSION [--from DIR] [--online] [--yes]\n"
          "lmx install remove NAME VERSION [--yes]\n"
          "Only --online --yes permits network access. Without --yes, add and remove print a plan.\n", out);
    return out == stderr ? 2 : 0;
}

int lmx_compact_run(int argc, char **argv)
{
    const char *action, *name = NULL, *version = NULL, *folder = NULL;
    int i, online = 0, consent = 0, remove;
    if (!argv || argc < 1) return 2;
    if (argc == 1 || (argc == 2 && !strcmp(argv[1], "check")))
        return check_data() ? 1 : lmx_loader_check();
    if (argc == 2 && !strcmp(argv[1], "about"))
        return lmx_loader_apply("about", NULL, NULL, NULL, 0, 0);
    if (argc == 2 && !strcmp(argv[1], "--help")) return usage(stdout);
    if (strcmp(argv[1], "install")) return usage(stderr);
    if (argc == 2 || (argc == 3 && !strcmp(argv[2], "--help"))) return usage(stdout);

    action = argv[2];
    remove = !strcmp(action, "remove");
    i = 3;
    if (remove || !strcmp(action, "add")) {
        if (argc < 5) return usage(stderr);
        name = argv[i++];
        version = argv[i++];
        if (!*name || !*version || *name == '-' || *version == '-') return usage(stderr);
    } else if (strcmp(action, "list")) {
        return usage(stderr);
    }
    while (i < argc) {
        const char *flag = argv[i++];
        if (!strcmp(flag, "--yes")) consent = 1;
        else if (!remove && !strcmp(flag, "--online")) online = 1;
        else if (!remove && !strcmp(flag, "--from") && !folder && i < argc && *argv[i])
            folder = argv[i++];
        else return usage(stderr);
    }
    return lmx_loader_apply(action, name, version, folder, online, consent);
}

#ifndef LMX_COMPACT_JNI
int main(int argc, char **argv)
{
    return lmx_compact_run(argc, argv);
}
#endif
