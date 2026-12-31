/* Native counterpart of adapt.py for hosts without Python. Keep the emitted
   C in binary mode so the packaging test can compare both paths byte for byte. */
#include <stdio.h>
#include <string.h>

static char line[1024 * 1024];

static int begins(const char *s, const char *prefix)
{
    return !strncmp(s, prefix, strlen(prefix));
}

static int translate(FILE *in, FILE *out)
{
    const char *decl = "static unsigned long ";
    const char *start = "CreateThread(NULL, 8388608U, &";
    const char *tail = ", callback, STACK_SIZE_PARAM_IS_A_RESERVATION, NULL)";
    const char *arg = "(void * argument);";
    const char *name = "l_Callback_thread_entry_to_ulong_win32_";
    const char *from[] = {"GetModuleFileNameA(", "_getcwd(", "MoveFileExA("};
    const char *to[] = {"lmx_nt_filename(", "lmx_nt_cwd(", "lmx_nt_replace("};
    char callback[128] = "";
    int gates = 0, entries = 0, memory = 0;
    while (fgets(line, sizeof line, in)) {
        char *p = line;
        if (!strchr(line, '\n') && !feof(in)) return 0;
        if (begins(line, "/*@ "))
            memory = begins(line, "/*@ definition l_Memory_") && !strstr(line, "long_parse_");
        if (!memory && !strcmp(line, "#if defined(_WIN32) && defined(__x86_64__)\n")) {
            fputs("#if defined(_WIN32) && defined(__i386__)\n", out);
            gates++;
            continue;
        }
        if (begins(line, decl) && begins(line + strlen(decl), name) && strstr(line, arg)) {
            size_t n;
            p += strlen(decl);
            n = (size_t)(strstr(p, arg) - p);
            if (n >= sizeof callback || *callback) return 0;
            memcpy(callback, p, n);
            callback[n] = 0;
            fprintf(out, "%sstatic DWORD WINAPI lmx_nt_entry(void *arg) { return %s(arg); }\n\n",
                    line, callback);
            continue;
        }
        while (*p) {
            size_t i;
            if (begins(p, start)) {
                p += strlen(start);
                if (!*callback || !begins(p, callback)) return 0;
                p += strlen(callback);
                if (!begins(p, tail)) return 0;
                p += strlen(tail);
                fputs("CreateThread(NULL, 0, lmx_nt_entry, callback, 0, NULL)", out);
                entries++;
                continue;
            }
            for (i = 0; i < 3; ++i) {
                if (!begins(p, from[i])) continue;
                fputs(to[i], out);
                p += strlen(from[i]);
                break;
            }
            if (i == 3) fputc(*p++, out);
        }
    }
    return !ferror(in) && !ferror(out) && gates && entries == 1;
}

int main(void)
{
    FILE *in = fopen("lmx.c", "rb"), *out;
    int ok;
    if (!in) return 1;
    out = fopen("nt.c", "wb");
    if (!out) { fclose(in); return 1; }
    ok = translate(in, out);
    if (fclose(out) || fclose(in)) ok = 0;
    if (!ok) fputs("Cannot adapt this Tool translation for NT x86\n", stderr);
    return !ok;
}
