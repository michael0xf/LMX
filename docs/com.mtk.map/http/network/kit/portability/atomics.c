/* Link probe only. Use the exact widths and spellings emitted by the Tool.
   The runtime of some C compilers already defines these five functions. */
#include <stdint.h>
#if !defined(__GNUC__) || defined(__clang__) || defined(__TINYC__)
unsigned int __atomic_load_4(void *, int);
uint64_t __atomic_load_8(void *, int);
void __atomic_store_4(void *, unsigned int, int);
void __atomic_store_8(void *, uint64_t, int);
unsigned int __atomic_exchange_4(void *, unsigned int, int);
#endif
static unsigned int flag;
static uint64_t word;
int main(void) {
    __atomic_store_4(&flag,1,3);
    __atomic_store_8(&word,__atomic_load_4(&flag,2),3);
    return (int)__atomic_exchange_4(&flag,(unsigned)__atomic_load_8(&word,2),5);
}
