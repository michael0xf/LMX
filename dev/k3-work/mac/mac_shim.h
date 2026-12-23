/* TEMPORARY, macOS only, until `os:` has the branch `mac:` in kernel/platform.lm2: the one function of the C of the
   kernel that macOS does not have. Given to TinyCC by -include beside the product's C; the C itself is not touched.
   pthread_get_stackaddr_np answers the highest address of the stack, pthread_attr_getstack wants the lowest. */
#include <pthread.h>
static int pthread_getattr_np(pthread_t thread, pthread_attr_t * attributes)
{
    size_t size = pthread_get_stacksize_np(thread);
    int made = pthread_attr_init(attributes);
    if (made != 0) {
        return made;
    }
    return pthread_attr_setstack(attributes, (char *)pthread_get_stackaddr_np(thread) - size, size);
}
