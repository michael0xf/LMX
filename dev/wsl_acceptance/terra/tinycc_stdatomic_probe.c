#include <stdatomic.h>

int main(void) {
    _Atomic(int) value = 0;
    atomic_store_explicit(&value, 1, memory_order_release);
    return atomic_load_explicit(&value, memory_order_acquire) == 1 ? 0 : 1;
}
