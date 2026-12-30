#ifndef LMX_COMMANDER_PORT_SESSIONS_H
#define LMX_COMMANDER_PORT_SESSIONS_H
#define nc_child_pid(id) (id)
/* L2 216 emits c.Name as Name. POSIX exposes these records as struct tags. */
#include <signal.h>
#include <sys/ioctl.h>
#if defined(__APPLE__)
#include <crt_externs.h>
#include <limits.h>
#include <mach-o/dyld.h>
#include <stdlib.h>
#define nc_environ (*_NSGetEnviron())
/* Resolve before the child's chdir. The original argv[0] may be relative. */
static char *nc_session_executable(void) {
    static char absolute[PATH_MAX];
    char name[PATH_MAX];
    uint32_t size = sizeof(name);
    if (_NSGetExecutablePath(name, &size)) return NULL;
    return realpath(name, absolute);
}
#elif defined(LMX_BUNDLED_MUSL)
#define nc_environ environ
/* Defined by gui/launch.c before including the generated program. */
static char *nc_session_executable(void);
#else
#define nc_environ environ
#define nc_session_executable() "/proc/self/exe"
#endif
typedef struct winsize NcTerminalSize;
typedef struct sigaction NcSignalAction;
#endif
