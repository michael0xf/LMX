#ifndef LMX_NAMED_TERMINAL_H
#define LMX_NAMED_TERMINAL_H
/* The WWM owner calls these functions serially, after authenticating the
   actor and checking the launch permission for the selected root. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <cJSON.h>
#include <sodium/randombytes.h>
#include <sodium/utils.h>
#include "pty.h"
#include "programs.h"

enum { NT_ACTORS=5, NT_SLOTS=2, NT_LOG=256*1024, NT_OUT=8192, NT_IN=4096 };
#define NT_LIMIT 9007199254740991ULL
typedef struct {
    char name[49], key[33], instance[33];
    char *root, *program;
    NtPty pty;
    int rows, cols, alive;
    uint64_t input, end;
    unsigned char *log;
} NtSession;
static NtSession nt_book[NT_ACTORS][NT_SLOTS];

static void nt_drop(NtSession *p) {
    if (p->alive) nt_stop(&p->pty);
    if (p->log) sodium_memzero(p->log, NT_LOG);
    free(p->log);
    free(p->root);
    free(p->program);
    memset(p, 0, sizeof *p);
}
static void nc_share_term_revoke(int actor) {
    if (actor >= 1 && actor <= NT_ACTORS)
        for (int i=0; i<NT_SLOTS; ++i) nt_drop(&nt_book[actor-1][i]);
}
/* A request for any file or program also checks detached sessions.
   Removing one listing leaves the participant's other programs alone. */
static void nc_share_term_refresh(const char *root, int actor, const NtPrograms *rules) {
    if (actor < 1 || actor > NT_ACTORS) return;
    for (int i=0; i<NT_SLOTS; ++i) {
        NtSession *p=&nt_book[actor-1][i];
        if (!p->log) continue;
        const char *program=nt_lookup(rules,actor,p->key);
        if (!program || !root || strcmp(p->root,root) || strcmp(p->program,program)) nt_drop(p);
    }
}
static void nc_share_term_shutdown(void) {
    for (int i=1; i<=NT_ACTORS; ++i) nc_share_term_revoke(i);
}
static cJSON *nt_error(const char *s) {
    cJSON *out = cJSON_CreateObject();
    if (out && cJSON_AddBoolToObject(out, "ok", 0) &&
        cJSON_AddStringToObject(out, "error", s)) return out;
    cJSON_Delete(out);
    return NULL;
}
#ifdef _WIN32
/* Return only numeric observations and fixed API labels. No child input,
   executable names, paths or owner environment cross this boundary. */
static cJSON *nt_diagnostic(cJSON *out, const NtPty *p, int ended) {
    if (!out) return NULL;
    if (!cJSON_AddNumberToObject(out,p->initial_error?"initialQueryError":"initialCode",
                                p->initial_error?p->initial_error:p->initial))
        goto failed;
    if (ended && p->detail[0] &&
        (!cJSON_AddStringToObject(out,"endReason",p->detail) ||
         !cJSON_AddNumberToObject(out,"win32",p->io_error) ||
         !cJSON_AddNumberToObject(out,p->query_error?"processQueryError":"processCode",
                                  p->query_error?p->query_error:p->code)))
        goto failed;
    return out;
failed:
    cJSON_Delete(out);
    return NULL;
}
#endif
static cJSON *nt_ok(void) {
    cJSON *out = cJSON_CreateObject();
    if (out && cJSON_AddBoolToObject(out, "ok", 1)) return out;
    cJSON_Delete(out);
    return NULL;
}
static cJSON *nt_field(cJSON *args, const char *key) {
    return cJSON_GetObjectItemCaseSensitive(args, key);
}
static int nt_count(cJSON *args, const char *key, uint64_t fallback,
                    uint64_t limit, uint64_t *out) {
    cJSON *field = nt_field(args, key);
    if (!field) {
        *out = fallback;
        return fallback <= limit;
    }
    if (!cJSON_IsNumber(field)) return 0;
    double number = cJSON_GetNumberValue(field);
    if (!(number >= 0 && number <= (double)limit)) return 0;
    *out = (uint64_t)number;
    return (double)*out == number;
}
static int nt_start(NtSession *p, const char *name, const char *root,
                    const char *program, int rows, int cols) {
    static int registered;
    if (!registered) {
        if (atexit(nc_share_term_shutdown)) return 0;
        registered = 1;
    }
    p->root = strdup(root);
    p->program = strdup(program);
    p->log = malloc(NT_LOG);
    if (!p->root || !p->program || !p->log ||
        !nt_spawn(&p->pty, root, program, rows, cols)) {
        nt_drop(p);
        return 0;
    }
    unsigned char id[16];
    randombytes_buf(id, sizeof id);
    sodium_bin2hex(p->instance, sizeof p->instance, id, sizeof id);
    strcpy(p->name, name);
    p->rows = rows;
    p->cols = cols;
    p->alive = 1;
    return 1;
}

/* One bounded, nonblocking read per turn. Backpressure stays in the PTY
   while nobody is attached. A retry at an older offset reuses the log. */
static cJSON *nt_output(NtSession *p, uint64_t offset) {
    if (p->alive && offset == p->end) {
        size_t at = (size_t)(p->end % NT_LOG);
        int room = NT_LOG - (int)at;
        int n = nt_read(&p->pty, p->log + at, room < NT_OUT ? room : NT_OUT);
        if (n < 0 || (n > 0 && p->end > NT_LIMIT - (unsigned)n)) {
            nt_stop(&p->pty);
            p->alive = 0;
        } else p->end += (unsigned)n;
    }
    uint64_t start = p->end > NT_LOG ? p->end - NT_LOG : 0;
    int gap = offset < start;
    if (gap) offset = start;
    size_t at = (size_t)(offset % NT_LOG);
    size_t count = (size_t)(p->end - offset);
    if (count > NT_OUT) count = NT_OUT;
    if (count > NT_LOG - at) count = NT_LOG - at;
    char hex[NT_OUT * 2 + 1];
    sodium_bin2hex(hex, sizeof hex, p->log + at, count);
    cJSON *out = nt_ok();
    if (out && cJSON_AddStringToObject(out, "instance", p->instance) &&
        cJSON_AddBoolToObject(out, "alive", p->alive) &&
        cJSON_AddNumberToObject(out, "offset", (double)offset) &&
        cJSON_AddStringToObject(out, "data", hex) &&
        cJSON_AddNumberToObject(out, "next", (double)(offset + count)) &&
        cJSON_AddNumberToObject(out, "input", (double)p->input) &&
        cJSON_AddBoolToObject(out, "gap", gap) &&
        cJSON_AddBoolToObject(out, "more", offset + count < p->end)) {
#ifdef _WIN32
        return nt_diagnostic(out, &p->pty, !p->alive);
#else
        return out;
#endif
    }
    cJSON_Delete(out);
    return NULL;
}
static cJSON *nc_share_term(const char *root, int actor, const char *op, cJSON *args,
                            const NtPrograms *rules) {
    if (!root || !*root || actor < 1 || actor > NT_ACTORS || !op || !cJSON_IsObject(args))
        return nt_error("Terminal unavailable");
    int opening = !strcmp(op, "termOpen");
    int closing = !strcmp(op, "termClose");
    if (!opening && !closing && strcmp(op, "termPoll"))
        return nt_error("Unknown terminal operation");
    const char *name = cJSON_GetStringValue(nt_field(args, "name"));
    if (!name || !*name || strlen(name) > 48 ||
        name[strspn(name, "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")])
        return nt_error("Use 1 to 48 letters, digits, dots, underscores or hyphens");
    cJSON *requested=nt_field(args,"program");
    const char *key=requested ? cJSON_GetStringValue(requested) : "";
    if (!key || (requested && !*key) || nt_field(args,"command") || nt_field(args,"args") ||
        nt_field(args,"argv") || nt_field(args,"path"))
        return nt_error("Choose a program by name only");
    const char *program=nt_lookup(rules,actor,key);
    if (!program || !*program)
        return nt_error(rules->listed || requested ? "Program not allowed" :
                        "Owner has not enabled an interactive program");
    NtSession *found = NULL, *empty = NULL;
    for (int i=0; i<NT_SLOTS; ++i) {
        NtSession *p = &nt_book[actor-1][i];
        if (!p->log) empty = p;
        else if (!strcmp(p->name, name) && !strcmp(p->key,key)) found = p;
    }
    cJSON *id = nt_field(args, "instance");
    if (id && !cJSON_IsString(id)) return nt_error("Invalid terminal instance");
    if (!found && closing && id) return nt_ok();
    if ((!opening || id) &&
        (!found || !id || strcmp(found->instance, cJSON_GetStringValue(id))))
        return nt_error("Terminal no longer available. Open it by name");
    if (closing) {
        nt_drop(found);
        return nt_ok();
    }
    uint64_t rows, cols, offset;
    if (!nt_count(args, "rows", found ? found->rows : 24, 256, &rows) || !rows ||
        !nt_count(args, "cols", found ? found->cols : 80, 512, &cols) || !cols)
        return nt_error("Invalid terminal size");
    if (!nt_count(args, "offset", 0, NT_LIMIT, &offset) || offset > (found ? found->end : 0))
        return nt_error("Invalid terminal output position");
    cJSON *data = nt_field(args, "data");
    if (opening && (data || nt_field(args, "input")))
        return nt_error("Send input only after opening the terminal");
    if (!found) {
        if (!empty) return nt_error("Close one of your two named terminals first");
        if (!nt_start(empty, name, root, program, (int)rows, (int)cols))
            return nt_error("Cannot start the program configured by the owner");
        strcpy(empty->key,key);
        found = empty;
    }
    unsigned char bytes[NT_IN];
    size_t size = 0;
    uint64_t input = found->input;
    if (data) {
        const char *hex = cJSON_GetStringValue(data);
        if (!hex || !nt_field(args, "input") ||
            !nt_count(args, "input", 0, found->input, &input) ||
            strlen(hex) > 2 * NT_IN ||
            sodium_hex2bin(bytes, sizeof bytes, hex, strlen(hex), NULL, &size, NULL) ||
            size > NT_LIMIT - input)
            return nt_error("Invalid terminal input or position");
    }
    if (found->alive && (found->rows != (int)rows || found->cols != (int)cols)) {
        if (!nt_resize(&found->pty, (int)rows, (int)cols))
            return nt_error("Cannot resize terminal");
        found->rows = (int)rows;
        found->cols = (int)cols;
    }
    /* A lost reply can be retried verbatim. A short write advances input
       only by the actual count. The client then sends the remaining suffix. */
    if (size && input == found->input) {
        int n = found->alive ? nt_write(&found->pty, bytes, (int)size) : -1;
        sodium_memzero(bytes, size);
        if (n < 0) {
#ifdef _WIN32
            if (found->pty.detail[0])
                return nt_diagnostic(nt_error(found->pty.detail), &found->pty, 1);
#endif
            return nt_error("Terminal is no longer accepting input");
        }
        found->input += (unsigned)n;
    }
    return nt_output(found, offset);
}
#endif
