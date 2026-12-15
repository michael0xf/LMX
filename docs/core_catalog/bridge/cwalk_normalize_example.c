/* Reviewed C99 adapter for the existing cwk_path_normalize catalogue gate.
 * Input is an exact one-NUL native string lease; output is a writable char
 * lease; capacity is checked size_t. The result preserves the full required
 * byte count, even when the output was truncated. Output capacity includes
 * NUL; the returned count excludes it. No graph pointer is cast to C storage.
 *
 * cwalk has process-wide path-style state. This profile requires that style is
 * configured before use and cannot be changed while any owner calls cwalk.
 * The existing host frame requires uint64_t/uintptr_t and admitted flat-address
 * comparisons; these optional C99 types are not a claim about every C99 target.
 * A host that cannot guarantee this must use an isolated native instance or
 * serialize the entire cwalk profile in its native service, not an L3 lock.
 */
#include "lmx_catalog_bridge.h"
#include "cwalk.h"
#include <stdint.h>

static int normalize_fail(lmx_catalog_frame *frame, int status)
{
    frame->status = status;
    return status;
}

static int normalize_read_input(lmx_catalog_frame *f, size_t i, const char **out)
{
    return lmx_catalog_read_cstring(f, i, out);
}

static int normalize_read_output(lmx_catalog_frame *f, size_t i, char **out)
{
    void *p = NULL;
    int rc = lmx_catalog_read_span(f, i, 1, 1, 1, &p);
    if (rc == LMXC_OK) *out = p;
    return rc;
}

static int normalize_end(const void *p, size_t bytes, uintptr_t *end)
{
    uintptr_t begin = (uintptr_t)p;
    if ((uintmax_t)bytes > (uintmax_t)UINTPTR_MAX - begin) return 0;
    *end = begin + (uintptr_t)bytes;
    return 1;
}

static int normalize_check(lmx_catalog_frame *f)
{
    const char *input;
    char *output;
    size_t capacity;
    uintptr_t ie, oe, ib, ob;
    int rc;
    if ((rc = normalize_read_input(f, 0, &input)) != LMXC_OK) return rc;
    if ((rc = normalize_read_output(f, 1, &output)) != LMXC_OK) return rc;
    if ((rc = lmx_catalog_read_size(f, 2, &capacity)) != LMXC_OK) return rc;
    if (capacity == 0 || capacity > f->arguments[1].span.length_bytes)
        return normalize_fail(f, LMXC_LENGTH);
    if (!normalize_end(input, f->arguments[0].span.length_bytes, &ie) ||
        !normalize_end(output, capacity, &oe))
        return normalize_fail(f, LMXC_RANGE);
    ib = (uintptr_t)input; ob = (uintptr_t)output;
    /* This draft deliberately admits disjoint storage only. It does not infer
     * cwalk's full alias contract from the const qualifier on input. */
    if (ib < oe && ob < ie) return normalize_fail(f, LMXC_RANGE);
    return LMXC_OK;
}

static int normalize_save(lmx_catalog_frame *f, size_t needed)
{
    if ((uintmax_t)needed > UINT64_MAX) return normalize_fail(f, LMXC_RANGE);
    return lmx_catalog_write_u64(f, (uint64_t)needed);
}

#ifdef LMX_CWALK_NORMALIZE_TEST
static unsigned native_calls;
static size_t counted_normalize(const char *path, char *buffer, size_t size)
{
    ++native_calls;
    return cwk_path_normalize(path, buffer, size);
}
#define cwk_path_normalize counted_normalize
#endif

#define LMXC99_ENABLE_CAPI_1470BBEF0221734D
#define LMXC99_TYPE_CAPI_1470BBEF0221734D_A0 const char *
#define LMXC99_TYPE_CAPI_1470BBEF0221734D_A1 char *
#define LMXC99_TYPE_CAPI_1470BBEF0221734D_A2 size_t
#define LMXC99_RESULT_CAPI_1470BBEF0221734D size_t
#define LMXC99_READ_CAPI_1470BBEF0221734D_A0 normalize_read_input
#define LMXC99_READ_CAPI_1470BBEF0221734D_A1 normalize_read_output
#define LMXC99_READ_CAPI_1470BBEF0221734D_A2 lmx_catalog_read_size
#define LMXC99_CHECK_CAPI_1470BBEF0221734D normalize_check
#define LMXC99_SAVE_CAPI_1470BBEF0221734D normalize_save
#include "generated_cwalk_normalize.c"

#ifdef LMX_CWALK_NORMALIZE_TEST
#undef cwk_path_normalize
#include <stdio.h>
#include <string.h>

static unsigned checks, failures;
static const unsigned char owner = 1, other_owner = 2;
static uint64_t generation = 7;
#define CHECK(x) do { ++checks; if (!(x)) { ++failures; \
    fprintf(stderr, "line %d: %s\n", __LINE__, #x); } } while (0)

static lmx_catalog_slot span(void *bytes, size_t length, int writable)
{
    lmx_catalog_slot result = {0};
    result.kind = LMXC_SPAN;
    result.span.bytes = bytes; result.span.length_bytes = length;
    result.span.alignment = 1; result.span.writable = writable;
    result.span.owner = &owner; result.span.live_generation = &generation;
    result.span.borrowed_generation = generation;
    return result;
}

static void reject(lmx_catalog_frame *f, int status, const char *output)
{
    unsigned previous = native_calls;
    CHECK(lmx_bridge_cwk_path_normalize_1470bbef0221734d(f) == status);
    CHECK(native_calls == previous);
    CHECK(strcmp(output, "unchanged") == 0);
    CHECK(f->result.kind == LMXC_NONE);
}

int main(void)
{
    char input[] = "/a/./b/../c//";
    char output[64] = "unchanged";
    char embedded[] = {'a', '\0', 'b', '\0'};
    char missing[] = {'a', 'b'};
    lmx_catalog_slot args[3] = {{0}};
    lmx_catalog_frame f = {0};
    cwk_path_set_style(CWK_STYLE_UNIX);
    f.abi_version = 1; f.owner = &owner; f.arguments = args; f.argument_count = 3;
    args[0] = span(input, sizeof input, 0);
    args[1] = span(output, sizeof output, 1);
    args[2].kind = LMXC_UNSIGNED; args[2].unsigned_value = sizeof output;
    CHECK(lmx_bridge_cwk_path_normalize_1470bbef0221734d(&f) == LMXC_OK);
    CHECK(strcmp(output, "/a/c") == 0);
    CHECK(f.result.kind == LMXC_UNSIGNED && f.result.unsigned_value == 4);
    args[2].unsigned_value = 3;
    CHECK(lmx_bridge_cwk_path_normalize_1470bbef0221734d(&f) == LMXC_OK);
    CHECK(strcmp(output, "/a") == 0);
    CHECK(f.result.unsigned_value == 4); /* Needed count is not written count. */
    args[2].unsigned_value = 1;
    CHECK(lmx_bridge_cwk_path_normalize_1470bbef0221734d(&f) == LMXC_OK);
    CHECK(output[0] == '\0' && f.result.unsigned_value == 4);
    strcpy(output, "unchanged");
    args[2].unsigned_value = 0; reject(&f, LMXC_LENGTH, output);
    args[2].unsigned_value = sizeof output + 1; reject(&f, LMXC_LENGTH, output);
    args[2].unsigned_value = sizeof output;
    args[0] = span(embedded, sizeof embedded, 0); reject(&f, LMXC_EMBEDDED_NUL, output);
    args[0] = span(missing, sizeof missing, 0); reject(&f, LMXC_LENGTH, output);
    args[0] = span(input, sizeof input, 0);
    args[0].span.owner = &other_owner; reject(&f, LMXC_OWNER, output);
    args[0].span.owner = &owner; --args[0].span.borrowed_generation; reject(&f, LMXC_EXPIRED, output);
    args[0] = span(input, sizeof input, 0);
    args[1].span.writable = 0; reject(&f, LMXC_READ_ONLY, output);
    args[1].span.writable = 1;
    args[2].kind = LMXC_SIGNED; args[2].signed_value = -1; reject(&f, LMXC_RANGE, output);
    args[2].kind = LMXC_REAL; reject(&f, LMXC_TYPE, output);
    args[2].kind = LMXC_UNSIGNED;
    f.argument_count = 2; reject(&f, LMXC_ARITY, output); f.argument_count = 3;
    args[1] = span(input, sizeof input, 1); args[2].unsigned_value = sizeof input;
    reject(&f, LMXC_RANGE, output); CHECK(strcmp(input, "/a/./b/../c//") == 0);
    args[1] = span(output, sizeof output, 1); args[2].unsigned_value = sizeof output;
    args[0] = span("", 1, 0);
    CHECK(lmx_bridge_cwk_path_normalize_1470bbef0221734d(&f) == LMXC_OK);
    CHECK(output[0] == '\0' && f.result.unsigned_value == 0);
    printf("{\"checks\":%u,\"failures\":%u,\"native_calls\":%u}\n", checks, failures, native_calls);
    return failures ? 1 : 0;
}
#endif
