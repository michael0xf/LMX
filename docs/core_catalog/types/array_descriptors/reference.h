#ifndef LMX_ARRAY_DESCRIPTOR_DRAFT_H
#define LMX_ARRAY_DESCRIPTOR_DRAFT_H

#include <stddef.h>

/* Opaque canonical Structure, not a new physical descriptor definition. */
struct Lmx;
typedef const struct Lmx *AdTypeRef;
#define LMX_POINTER_SIZE (sizeof(AdTypeRef))

enum AdStatus {
    AD_OK = 0, AD_BAD_SOURCE, AD_BAD_AXIS, AD_LENGTH, AD_UNKNOWN, AD_OVERFLOW
};

struct AdAxis { int known; size_t extent; };

/* These readers bridge EXISTING canonical metadata. No secondary interner.
 * rank/axis must reject non-Array descriptions, never infer a schema by names.
 * A 0 return signals refusal. read_length sees only an admitted Array value.
 * Under the lease, rank/axis are pure deterministic metadata reads. Repeating
 * a successfully read (type,axis) cannot allocate, run code or newly fail.
 * This is part of the reader contract, needed for no-partial-write export. */
struct AdReader {
    void *context;
    int (*rank)(void *, AdTypeRef, size_t *);
    int (*axis)(void *, AdTypeRef, size_t, struct AdAxis *);
    int (*read_length)(void *, const void *, size_t *);
};

/* Temporary query under the caller's existing lifetime/no-resize lease.
 * No copied shape, strides or per-instance canonical descriptor. */
struct AdQuery {
    AdTypeRef type;
    const struct AdReader *reader;
    size_t length;
};

/* PRECONDITION: value and its prefix belong to one admitted live graph record.
 * Not a validator for arbitrary numeric addresses, dense elements or C locals.
 * Canonical pointer bytes are loaded with memcpy, not aliased through size_t*. */
enum AdStatus ad_open_admitted_value(const void *value,
                                    const struct AdReader *reader,
                                    struct AdQuery *out);
enum AdStatus ad_rank(const struct AdQuery *, size_t *);
enum AdStatus ad_axis(const struct AdQuery *, size_t, struct AdAxis *);
enum AdStatus ad_extent(const struct AdQuery *, size_t, size_t *);

/* Owning row-major dense access only; views use their admitted access context. */
enum AdStatus ad_dense_stride(const struct AdQuery *, size_t, size_t *);

/* Optional explicit foreign-ABI packing into caller-provided transient space.
 * With the stable reader contract above, refusal leaves out unchanged.
 * This is not an extra shape owned by each Array. */
enum AdStatus ad_export_shape(const struct AdQuery *, size_t *, size_t);

#endif
