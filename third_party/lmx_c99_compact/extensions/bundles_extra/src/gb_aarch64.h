/* Included in the generated gb view at its architecture-specific atomic API.
 * GCC and Clang implement these builtins for native 32- and 64-bit words.
 * compare_exchange returns the original value on both success and failure.
 */
#define LMX_GB_ATOMICS(bits, T) \
gb_inline T gb_atomic##bits##_load(gbAtomic##bits const volatile *a) { \
    return __atomic_load_n(&a->value, __ATOMIC_SEQ_CST); \
} \
gb_inline void gb_atomic##bits##_store(gbAtomic##bits volatile *a, T x) { \
    __atomic_store_n(&a->value, x, __ATOMIC_SEQ_CST); \
} \
gb_inline T gb_atomic##bits##_compare_exchange(gbAtomic##bits volatile *a, T expected, T desired) { \
    __atomic_compare_exchange_n(&a->value, &expected, desired, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST); \
    return expected; \
} \
gb_inline T gb_atomic##bits##_exchanged(gbAtomic##bits volatile *a, T desired) { \
    return __atomic_exchange_n(&a->value, desired, __ATOMIC_SEQ_CST); \
} \
gb_inline T gb_atomic##bits##_fetch_add(gbAtomic##bits volatile *a, T x) { \
    return __atomic_fetch_add(&a->value, x, __ATOMIC_SEQ_CST); \
} \
gb_inline T gb_atomic##bits##_fetch_and(gbAtomic##bits volatile *a, T x) { \
    return __atomic_fetch_and(&a->value, x, __ATOMIC_SEQ_CST); \
} \
gb_inline T gb_atomic##bits##_fetch_or(gbAtomic##bits volatile *a, T x) { \
    return __atomic_fetch_or(&a->value, x, __ATOMIC_SEQ_CST); \
}
LMX_GB_ATOMICS(32, i32)
LMX_GB_ATOMICS(64, i64)
#undef LMX_GB_ATOMICS
