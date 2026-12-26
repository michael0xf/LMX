/* miniz selects <sys/utime.h> for TinyCC even on Darwin.
   Keep archive timestamps using the SDK's POSIX declarations. */
#include <utime.h>
