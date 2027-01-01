/* Default static inline emits no code when there is no call from main. */
#define MTDEF extern
#define MT_IMPLEMENTATION
#include <mint.h>
