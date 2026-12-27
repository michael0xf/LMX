#include "tables.inc"
#if !defined(_WIN32)
#include <dlfcn.h>
#endif

/* Only an explicitly authorized, local native module is opened. Its
   initialization code runs in the host process. Never load on lookup,
   parse, or when a document merely mentions a module. */
static void api_unload(api_doc *d)
{
#if defined(_WIN32)
    FreeLibrary((HMODULE)d->library);
#else
    dlclose(d->library);
#endif
    d->library = NULL;
    d->module = NULL;
}

static int api_load(api_doc *d, const char *path)
{
    const lmx_module *(*describe)(void);
#if defined(_WIN32)
    WCHAR wide[LI_CAP];
    if (!path[0] || path[1] != ':' || (path[2] != '/' && path[2] != '\\') ||
        !li_wide(path, wide)) return LMX_ARGUMENT;
    if (li_kind(path) != 1) return LMX_IO;
    d->library = LoadLibraryExW(wide, NULL,
                                LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32);
    if (!d->library) return LMX_UNAVAILABLE;
    describe = (const lmx_module *(*)(void))GetProcAddress((HMODULE)d->library, "lmx_module_v1");
#else
    if (path[0] != '/') return LMX_ARGUMENT;
    if (li_kind(path) != 1) return LMX_IO;
    d->library = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!d->library) return LMX_UNAVAILABLE;
    describe = (const lmx_module *(*)(void))dlsym(d->library, "lmx_module_v1");
#endif
    if (!describe || !(d->module = describe()) || d->module->abi != LMX_MODULE_ABI ||
        !d->module->entries || !d->module->count || d->module->count > 65536) return LMX_FORMAT;
    for (size_t i = 0; i < d->module->count; ++i) {
        const lmx_entry *entry = d->module->entries + i;
        if (!entry->call || !entry->id || !*entry->id || !entry->name || !*entry->name ||
            entry->argc > 256 || !api_utf8(entry->name, strlen(entry->name)) ||
            (entry->standard && !api_utf8(entry->standard, strlen(entry->standard)))) return LMX_FORMAT;
    }
    return 0;
}

static int api_attach(lmx_ctx *c, lmx_val *source, lmx_val *options, lmx_val **out)
{
    api_item consent, path;
    char absolute[LI_CAP];
    api_doc *d;
    int rc;
    if (api_arg(options, "consent", &consent) || consent.kind != LMX_BOOL || !consent.integer)
        return LMX_DENIED;
    if (!source || source->item.kind != LMX_TEXT || source->doc->arena) return LMX_ARGUMENT;
    path = source->item;
    if (!path.length || path.length >= sizeof absolute || memchr(path.bytes, 0, path.length))
        return LMX_ARGUMENT;
    memcpy(absolute, path.bytes, path.length);
    absolute[path.length] = 0;
    d = api_document(c, 0);
    if (!d) return LMX_MEMORY;
    rc = api_load(d, absolute);
    if (!rc && !(*out = api_handle(c, d, (api_item){.kind = LMX_RESOURCE}))) rc = LMX_MEMORY;
    api_drop(d);
    return rc;
}

static int api_detach(lmx_ctx *c, lmx_val *owner, lmx_val **out)
{
    if (!owner || owner->item.kind != LMX_RESOURCE || !owner->doc->module) return LMX_TYPE;
    if (owner->doc->refs != 1) return LMX_BUSY;
    *out = api_empty(c, LMX_NULL);
    if (!*out) return LMX_MEMORY;
    api_unload(owner->doc);
    ++owner->doc->version;
    return 0;
}

lmx_val *LMX_CALL lmx_do(lmx_ctx *c, const char *op, lmx_val *input, lmx_val *options)
{
    lmx_val *result = NULL;
    if (api_enter(c, "lmx_do")) return NULL;
    if (!op || !*op || !api_utf8(op, strlen(op))) api_error_code(c, LMX_ARGUMENT);
    else if ((!input || !api_check(c, input)) && (!options || !api_check(c, options))) {
        int rc;
        api_reset(c, op);
        if (!strncmp(op, "table.", 6)) rc = api_table_op(c, op + 6, input, options, &result);
        else if (!strcmp(op, "module.attach")) rc = api_attach(c, input, options, &result);
        else if (!strcmp(op, "module.detach")) rc = api_detach(c, input, &result);
        else rc = LMX_UNAVAILABLE;
        if (rc) api_error_code(c, rc);
    }
    api_leave(c);
    return result;
}

lmx_val *LMX_CALL lmx_bind(lmx_val *owner, const char *name)
{
    lmx_val *result = NULL;
    const lmx_entry *found = NULL;
    const lmx_module *m;
    int rc = api_begin(owner, "lmx_bind");
    if (rc) return NULL;
    m = owner->doc->module;
    if (!name || !*name || !api_utf8(name, strlen(name))) rc = LMX_ARGUMENT;
    else if (!m || owner->item.kind != LMX_RESOURCE) rc = LMX_UNAVAILABLE;
    else {
        for (size_t i = 0; i < m->count; ++i) {
            const lmx_entry *entry = m->entries + i;
            if (strcmp(entry->name, name) && strcmp(entry->id, name) &&
                (!entry->standard || strcmp(entry->standard, name))) continue;
            if (found) { rc = LMX_AMBIGUOUS; break; }
            found = entry;
        }
        if (!found) rc = LMX_UNAVAILABLE;
    }
    if (!rc) {
        result = api_handle(owner->ctx, owner->doc, (api_item){.kind = LMX_METHOD});
        if (result) result->method = found;
        else rc = LMX_MEMORY;
    }
    api_end(owner, rc);
    return result;
}

lmx_val *LMX_CALL lmx_invoke(lmx_val *method, size_t argc, lmx_val *const *argv, lmx_val *named)
{
    int rc;
    long args[256], value;
    lmx_val *out = NULL;
    if (api_begin(method, "lmx_invoke")) return NULL;
    rc = argc > 256 ? LMX_LIMIT : argc && !argv ? LMX_ARGUMENT : 0;
    if (!rc && named) rc = api_check(method->ctx, named);
    for (size_t i = 0; i < argc && !rc; ++i) rc = api_check(method->ctx, argv[i]);
    if (!rc && !method->method) rc = LMX_TYPE;
    if (!rc && (named || method->method->argc != argc)) rc = LMX_ARGUMENT;
    for (size_t i = 0; i < argc && !rc; ++i) {
        api_item arg = api_scalar(argv[i]->doc, argv[i]->item);
        if (arg.kind != LMX_INTEGER) rc = LMX_TYPE;
        else if (arg.range) rc = LMX_RANGE;
        else args[i] = arg.integer;
    }
    if (!rc) {
        /* Allocate before a possible side effect in the attached code. */
        out = api_value(method->ctx, (api_item){.kind = LMX_INTEGER});
        if (!out) rc = LMX_MEMORY;
        else {
            rc = method->method->call(argc ? args : NULL, &value);
            if (rc) {
                lmx_release(out);
                out = NULL;
                if (rc < 0 || rc > LMX_CONFLICT) rc = LMX_FOREIGN;
            } else out->item.integer = value;
        }
    }
    api_end(method, rc);
    return out;
}
