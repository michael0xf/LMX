#include "reference.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

/* Test double ONLY. The production canonical Structure has no prescribed
 * public rank/axes C layout; reference.c accesses it solely through readers. */
struct Lmx { size_t rank; const struct AdAxis *axes; };
struct Record { unsigned char bytes[LMX_POINTER_SIZE + sizeof(size_t)]; };

static int rank_of(void *ctx, AdTypeRef t, size_t *out)
{ (void)ctx; if (!t) return 0; *out = t->rank; return 1; }
static int axis_of(void *ctx, AdTypeRef t, size_t i, struct AdAxis *out)
{ (void)ctx; if (!t || i >= t->rank) return 0; *out = t->axes[i]; return 1; }
static int length_of(void *ctx, const void *v, size_t *out)
{ (void)ctx; memcpy(out, v, sizeof *out); return 1; }
static const struct AdReader reader = { NULL, rank_of, axis_of, length_of };
static enum AdStatus open_record(struct Record *r, AdTypeRef t, size_t length,
                                 struct AdQuery *q)
{
    memcpy(r->bytes, &t, sizeof t);
    memcpy(r->bytes + sizeof t, &length, sizeof length);
    return ad_open_admitted_value(r->bytes + sizeof t, &reader, q);
}
static void pass(const char *name) { printf("PASS %s\n", name); }

int main(void)
{
    const struct AdAxis a23[] = {{1,2},{1,3}};
    const struct AdAxis a3[] = {{0,0},{1,3}};
    const struct AdAxis auu[] = {{0,0},{0,0}};
    const struct AdAxis a203[] = {{1,2},{1,0},{1,3}};
    const struct AdAxis au0[] = {{0,0},{1,0}};
    const struct AdAxis au[] = {{0,0}};
    const struct AdAxis au_huge[] = {{0,0},{1,SIZE_MAX},{1,SIZE_MAX}};
    const struct AdAxis a_huge_zero[] = {{1,SIZE_MAX},{1,0},{1,SIZE_MAX}};
    const struct AdAxis a_zero_huge[] = {{1,0},{1,SIZE_MAX},{1,SIZE_MAX}};
    const struct AdAxis a_bad[] = {{2,3}};
    const struct AdAxis a_2u0[] = {{1,2},{0,0},{1,0}};
    const struct AdAxis a_20u[] = {{1,2},{1,0},{0,0}};
    const struct Lmx t23 = {2,a23}, t3 = {2,a3}, tuu = {2,auu};
    const struct Lmx t203 = {3,a203}, tu0 = {2,au0}, tu = {1,au};
    const struct Lmx tu_huge = {3,au_huge}, thz = {3,a_huge_zero};
    const struct Lmx tzh = {3,a_zero_huge}, tbad = {1,a_bad}, tr0 = {0,NULL};
    const struct Lmx t2u0 = {3,a_2u0}, t20u = {3,a_20u};
    struct Record r1, r2;
    struct AdQuery q1, q2;
    struct AdAxis axis;
    size_t n, packed[3] = {91,92,93};
    unsigned char snapshot[sizeof r1.bytes];

    assert(open_record(&r1,&t23,6,&q1) == AD_OK);
    assert(open_record(&r2,&t23,6,&q2) == AD_OK);
    assert(q1.type == q2.type && q1.type == &t23 && q1.type->axes == a23);
    assert(ad_rank(&q1,&n) == AD_OK && n == 2);
    pass("canonical_type_and_axes_shared");

    memcpy(snapshot,r1.bytes,sizeof snapshot);
    assert(ad_extent(&q1,0,&n) == AD_OK && n == 2);
    assert(ad_dense_stride(&q1,0,&n) == AD_OK && n == 3);
    assert(ad_dense_stride(&q1,1,&n) == AD_OK && n == 1);
    assert(memcmp(snapshot,r1.bytes,sizeof snapshot) == 0);
    pass("fixed_shape_and_read_only_queries");

    assert(open_record(&r1,&t3,6,&q1) == AD_OK);
    assert(ad_axis(&q1,0,&axis) == AD_OK && axis.known == 0);
    assert(ad_extent(&q1,0,&n) == AD_OK && n == 2);
    assert(q1.type == &t3 && t3.axes[0].known == 0);
    pass("single_unknown_derived_without_type_narrowing");

    assert(open_record(&r2,&t3,9,&q2) == AD_OK);
    assert(q1.type == q2.type);
    assert(ad_extent(&q2,0,&n) == AD_OK && n == 3);
    assert(ad_extent(&q1,0,&n) == AD_OK && n == 2);
    pass("different_lengths_same_shared_type");

    assert(open_record(&r1,&t3,7,&q1) == AD_LENGTH);
    assert(open_record(&r1,&t23,5,&q1) == AD_LENGTH);
    pass("constraint_length_mismatch");

    assert(open_record(&r1,&tuu,6,&q1) == AD_OK);
    n = 88;
    assert(ad_extent(&q1,0,&n) == AD_UNKNOWN && n == 88);
    assert(ad_export_shape(&q1,packed,2) == AD_UNKNOWN);
    assert(packed[0] == 91 && packed[1] == 92);
    pass("multiple_unknowns_and_no_partial_export");

    assert(open_record(&r1,&t203,0,&q1) == AD_OK);
    assert(ad_export_shape(&q1,packed,3) == AD_OK);
    assert(packed[0] == 2 && packed[1] == 0 && packed[2] == 3);
    assert(ad_dense_stride(&q1,0,&n) == AD_OK && n == 0);
    pass("fixed_zero_preserves_other_axes");

    assert(open_record(&r1,&tu0,0,&q1) == AD_OK);
    assert(ad_axis(&q1,1,&axis) == AD_OK && axis.known && axis.extent == 0);
    assert(ad_extent(&q1,0,&n) == AD_UNKNOWN);
    assert(ad_extent(&q1,1,&n) == AD_OK && n == 0);
    assert(open_record(&r1,&tu0,1,&q1) == AD_LENGTH);
    pass("known_zero_does_not_invent_unknown_extent");

    assert(open_record(&r1,&tu,0,&q1) == AD_OK);
    assert(ad_extent(&q1,0,&n) == AD_OK && n == 0);
    assert(open_record(&r1,&tu,17,&q1) == AD_OK);
    assert(ad_extent(&q1,0,&n) == AD_OK && n == 17);
    pass("rank_one_uses_length");

    assert(open_record(&r1,&tu_huge,0,&q1) == AD_OK);
    assert(ad_extent(&q1,0,&n) == AD_OK && n == 0);
    pass("empty_unknown_without_known_product_overflow");

    assert(open_record(&r1,&thz,0,&q1) == AD_OK);
    assert(ad_dense_stride(&q1,0,&n) == AD_OK && n == 0);
    pass("zero_suffix_before_stride_multiplication");

    assert(open_record(&r1,&t2u0,0,&q1) == AD_OK);
    assert(ad_dense_stride(&q1,0,&n) == AD_OK && n == 0);
    assert(ad_extent(&q1,1,&n) == AD_UNKNOWN);
    assert(open_record(&r1,&t20u,0,&q1) == AD_OK);
    assert(ad_dense_stride(&q1,0,&n) == AD_OK && n == 0);
    assert(ad_extent(&q1,2,&n) == AD_UNKNOWN);
    pass("known_zero_suffix_precedes_unresolved_extent");

    assert(open_record(&r1,&tzh,0,&q1) == AD_OK);
    n = 77;
    assert(ad_dense_stride(&q1,0,&n) == AD_OVERFLOW && n == 77);
    pass("empty_array_does_not_hide_native_stride_overflow");

    assert(open_record(&r1,&t23,6,&q1) == AD_OK);
    assert(ad_axis(&q1,2,&axis) == AD_BAD_AXIS);
    assert(ad_extent(&q1,2,&n) == AD_BAD_AXIS);
    assert(ad_dense_stride(&q1,2,&n) == AD_BAD_AXIS);
    assert(ad_export_shape(&q1,packed,3) == AD_BAD_AXIS);
    pass("axis_and_explicit_output_length_checks");

    assert(open_record(&r1,&tbad,0,&q1) == AD_BAD_SOURCE);
    assert(open_record(&r1,&tr0,0,&q1) == AD_BAD_SOURCE);
    assert(ad_open_admitted_value(NULL,&reader,&q1) == AD_BAD_SOURCE);
    pass("invalid_description_and_null_source_refused");

    assert(open_record(&r1,&t23,6,&q1) == AD_OK);
    assert(ad_export_shape(&q1,packed,2) == AD_OK);
    assert(packed[0] == 2 && packed[1] == 3);
    assert(q1.type->axes == a23);
    pass("explicit_transient_native_shape_export");

    printf("PASS address_slot_abi LMX_POINTER_SIZE=%zu sizeof_size_t=%zu\n",
           LMX_POINTER_SIZE,sizeof(size_t));
    return 0;
}
