/* haiku, for the probe only (not in third_party): TinyCC has no GCC builtins; these are the same bit counts */
static inline int __builtin_clz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 0x80000000u)) { x <<= 1; n++; } return n; }
static inline int __builtin_clzll(unsigned long long x) { int n = 0; if (!x) return 64; while (!(x & 0x8000000000000000ull)) { x <<= 1; n++; } return n; }
static inline int __builtin_ctz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 1u)) { x >>= 1; n++; } return n; }
