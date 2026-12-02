#include "reference.h"
#include <stdint.h>
#include <string.h>

enum AdStatus ad_rank(const struct AdQuery *q, size_t *out)
{
    size_t rank;
    if (!q || !out || !q->type || !q->reader || !q->reader->rank ||
        !q->reader->axis ||
        !q->reader->rank(q->reader->context, q->type, &rank) || rank == 0)
        return AD_BAD_SOURCE;
    *out = rank;
    return AD_OK;
}

enum AdStatus ad_axis(const struct AdQuery *q, size_t axis, struct AdAxis *out)
{
    size_t rank;
    struct AdAxis a;
    enum AdStatus s = ad_rank(q, &rank);
    if (s != AD_OK) return s;
    if (!out) return AD_BAD_SOURCE;
    if (axis >= rank) return AD_BAD_AXIS;
    if (!q->reader->axis(q->reader->context, q->type, axis, &a) ||
        (a.known != 0 && a.known != 1)) return AD_BAD_SOURCE;
    *out = a;
    return AD_OK;
}

/* Divide length by known nonzero factors instead of multiplying a possibly
 * overflowing known product. This also correctly derives 0 when length=0 and
 * a sole unknown axis accompanies arbitrarily large positive known axes. */
static enum AdStatus scan(const struct AdQuery *q, size_t *unknown,
                          int *has_zero, size_t *quotient)
{
    size_t rank, i, missing = 0, remainder = q->length;
    int zero = 0;
    struct AdAxis a;
    enum AdStatus s = ad_rank(q, &rank);
    if (s != AD_OK) return s;
    for (i = 0; i < rank; ++i) {
        s = ad_axis(q, i, &a);
        if (s != AD_OK) return s;
        if (!a.known) ++missing;
        else if (a.extent == 0) zero = 1;
    }
    if (zero) {
        if (q->length != 0) return AD_LENGTH;
    } else {
        for (i = 0; i < rank; ++i) {
            s = ad_axis(q, i, &a);
            if (s != AD_OK) return s;
            if (a.known) {
                if (remainder % a.extent != 0) return AD_LENGTH;
                remainder /= a.extent;
            }
        }
        if (missing == 0 && remainder != 1) return AD_LENGTH;
    }
    *unknown = missing;
    *has_zero = zero;
    *quotient = remainder;
    return AD_OK;
}

enum AdStatus ad_open_admitted_value(const void *value,
                                    const struct AdReader *reader,
                                    struct AdQuery *out)
{
    struct AdQuery q;
    size_t missing, quotient;
    int zero;
    enum AdStatus s;
    if (!value || !out || !reader || !reader->read_length) return AD_BAD_SOURCE;
    memcpy(&q.type, (const unsigned char *)value - LMX_POINTER_SIZE, LMX_POINTER_SIZE);
    q.reader = reader;
    if (!reader->read_length(reader->context, value, &q.length)) return AD_BAD_SOURCE;
    s = scan(&q, &missing, &zero, &quotient);
    if (s != AD_OK) return s;
    *out = q;
    return AD_OK;
}

enum AdStatus ad_extent(const struct AdQuery *q, size_t axis, size_t *out)
{
    struct AdAxis a;
    size_t missing, quotient;
    int zero;
    enum AdStatus s = ad_axis(q, axis, &a);
    if (s != AD_OK) return s;
    if (!out) return AD_BAD_SOURCE;
    s = scan(q, &missing, &zero, &quotient);
    if (s != AD_OK) return s;
    if (a.known) *out = a.extent;
    else if (missing == 1 && !zero) *out = quotient;
    else return AD_UNKNOWN;
    return AD_OK;
}

enum AdStatus ad_dense_stride(const struct AdQuery *q, size_t axis, size_t *out)
{
    size_t rank, i, extent, product = 1;
    struct AdAxis constraint;
    int zero = 0;
    enum AdStatus s = ad_rank(q, &rank);
    if (s != AD_OK) return s;
    if (!out) return AD_BAD_SOURCE;
    if (axis >= rank) return AD_BAD_AXIS;
    /* Validate the source and detect suffix zero before any multiplication. */
    { size_t missing, quotient; int known_zero;
      s = scan(q, &missing, &known_zero, &quotient);
      if (s != AD_OK) return s; }
    /* A known zero fixes the entire suffix product even if another suffix
     * extent is unknown: [2][][0] and [2][0][] both have outer stride zero. */
    for (i = axis + 1; i < rank; ++i) {
        s = ad_axis(q, i, &constraint);
        if (s != AD_OK) return s;
        if (constraint.known && constraint.extent == 0) {
            *out = 0;
            return AD_OK;
        }
    }
    for (i = axis + 1; i < rank; ++i) {
        s = ad_extent(q, i, &extent);
        if (s != AD_OK) return s;
        if (extent == 0) zero = 1;
    }
    if (zero) { *out = 0; return AD_OK; }
    for (i = axis + 1; i < rank; ++i) {
        s = ad_extent(q, i, &extent);
        if (s != AD_OK) return s;
        if (extent > SIZE_MAX / product) return AD_OVERFLOW;
        product *= extent;
    }
    *out = product;
    return AD_OK;
}

enum AdStatus ad_export_shape(const struct AdQuery *q, size_t *out, size_t count)
{
    size_t rank, i, extent;
    enum AdStatus s = ad_rank(q, &rank);
    if (s != AD_OK) return s;
    if (!out) return AD_BAD_SOURCE;
    if (count != rank) return AD_BAD_AXIS;
    for (i = 0; i < rank; ++i) {
        s = ad_extent(q, i, &extent);
        if (s != AD_OK) return s;
    }
    /* Immutable TYPE and stable source length are held for both passes. */
    for (i = 0; i < rank; ++i) {
        s = ad_extent(q, i, &extent);
        if (s != AD_OK) return s;
        out[i] = extent;
    }
    return AD_OK;
}
