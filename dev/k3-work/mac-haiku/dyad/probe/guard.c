#include <stddef.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
/* block ends exactly at a PROT_NONE guard page: one byte past the end faults */
void *guard_realloc(void *old, int n) {
  size_t want = (size_t) (n > 0 ? n : 1), page = (size_t) sysconf(_SC_PAGESIZE);
  size_t data = (want + 16 + page - 1) / page * page;
  char *base = mmap(NULL, data + page, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON, -1, 0);
  char *user;
  if (base == MAP_FAILED) return NULL;
  mprotect(base + data, page, PROT_NONE);
  user = base + data - want;
  ((size_t *) (user - 16))[0] = want;
  if (old) {
    size_t was = ((size_t *) ((char *) old - 16))[0];
    memcpy(user, old, was < want ? was : want);
  }
  return user;
}
