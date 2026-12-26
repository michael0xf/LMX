#ifndef LMX_NAMED_PROGRAMS_H
#define LMX_NAMED_PROGRAMS_H

/* The policy reader lends the arena for one callback only. Keep a private,
   bounded copy on the stack until this request finishes. No client supplies
   a program path or a list of participants. */
enum { NT_APPS=16 };
typedef struct {
    char key[33];
    char *path;
    unsigned members;
} NtApp;
typedef struct {
    int listed, count;
    size_t used;
    NtApp apps[NT_APPS];
    char paths[4096];
} NtPrograms;

static int nt_program_add(NtPrograms *rules, const char *key, const void *path,
                          size_t n, const void *members, size_t bytes) {
    if (rules->count >= NT_APPS || !n || n >= sizeof rules->paths - rules->used ||
        memchr(path, 0, n)) return 0;
    for (int i=0; i<rules->count; ++i)
        if (!strcmp(rules->apps[i].key,key)) return 0;

    NtApp *app=&rules->apps[rules->count];
    strcpy(app->key,key); /* validated by door.token */
    app->path=rules->paths+rules->used;
    memcpy(app->path,path,n);
    app->path[n]=0;
    if (strpbrk(app->path,"\r\n")) return 0;
#ifdef _WIN32
    WCHAR wide[MAX_PATH];
    if (!nt_drive_path(app->path,wide)) return 0;
#else
    if (app->path[0]!='/') return 0;
#endif
    const char *s=members;
    for (size_t i=0; i<bytes;) {
        if (s[i]==' ') { ++i; continue; }
        if (bytes-i<5 || memcmp(s+i,"slot",4) ||
            s[i+4]<'1' || s[i+4]>'5' || (bytes-i>5 && s[i+5]!=' ')) return 0;
        unsigned bit=1u<<(s[i+4]-'1');
        if (app->members & bit) return 0;
        app->members |= bit;
        i+=5;
    }
    rules->used+=n+1;
    ++rules->count;
    return 1;
}

/* Empty key means the old single-program policy. An empty, malformed or
   inaccessible list must never fall back to LMX_SHARE_PROGRAM. */
static const char *nt_lookup(const NtPrograms *rules, int actor, const char *key) {
    if (!rules->listed) return !*key ? nt_program() : NULL;
    for (int i=0; i<rules->count; ++i) {
        const NtApp *app=&rules->apps[i];
        if (!strcmp(app->key,key) && (app->members & (1u<<(actor-1)))) return app->path;
    }
    return NULL;
}
static void nt_program_names(cJSON *out, const NtPrograms *rules, int actor) {
    if (!rules->listed) return;
    cJSON *names=cJSON_AddArrayToObject(out,"programs");
    if (!names) return;
    for (int i=0; i<rules->count; ++i) {
        const NtApp *app=&rules->apps[i];
        if (app->members & (1u<<(actor-1))) {
            cJSON *item=cJSON_CreateString(app->key);
            if (!cJSON_AddItemToArray(names,item)) cJSON_Delete(item);
        }
    }
}
#endif
