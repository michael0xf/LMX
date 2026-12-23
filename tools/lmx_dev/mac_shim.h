/* TEMPORARY, macOS only, until `os:` has the branch `mac:` in kernel/platform.lm2: the one function of the C of the
   kernel that macOS does not have. Given to TinyCC by -include beside the product's C; the C itself is not touched.
   pthread_get_stackaddr_np answers the highest address of the stack, pthread_attr_getstack wants the lowest.
   pthread_attr_setstack takes whole pages only, and the stack of a thread other than the main one begins and ends
   inside a page: the bounds are moved inwards to whole pages, so the kernel is told of no byte that is not there. */
#include <pthread.h>
#include <stdint.h>
#include <unistd.h>
static int pthread_getattr_np(pthread_t thread, pthread_attr_t * attributes)
{
    uintptr_t page = (uintptr_t)sysconf(_SC_PAGESIZE);
    uintptr_t top = (uintptr_t)pthread_get_stackaddr_np(thread);
    uintptr_t low = (top - pthread_get_stacksize_np(thread) + page - 1) & ~(page - 1);
    int made = pthread_attr_init(attributes);
    if (made != 0) {
        return made;
    }
    return pthread_attr_setstack(attributes, (void *)low, (size_t)((top - low) & ~(page - 1)));
}

/* TEMPORARY, the second place of `mac:`: the kernel asks the system where its binary stands by
   readlink("/proc/self/exe") (Platform buffer_size\binary), and macOS has no /proc. Every other path goes to the
   system's readlink. */
#include <string.h>
extern int _NSGetExecutablePath(char * buffer, uint32_t * size);
static ssize_t lmx_mac_readlink(const char * path, char * buffer, size_t size)
{
    uint32_t room = (uint32_t)size;
    if (strcmp(path, "/proc/self/exe") != 0) {
        return readlink(path, buffer, size);
    }
    if (_NSGetExecutablePath(buffer, &room) != 0) {
        return -1;
    }
    return (ssize_t)strlen(buffer);
}
#define readlink lmx_mac_readlink
