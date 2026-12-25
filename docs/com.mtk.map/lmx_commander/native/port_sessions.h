#ifndef LMX_COMMANDER_PORT_SESSIONS_H
#define LMX_COMMANDER_PORT_SESSIONS_H
/* L2 216 emits c.Name as Name. POSIX exposes these records as struct tags. */
#include <signal.h>
#include <sys/ioctl.h>
#if defined(__APPLE__)
#include <crt_externs.h>
#define nc_environ (*_NSGetEnviron())
#else
#define nc_environ environ
#endif
typedef struct winsize NcTerminalSize;
typedef struct sigaction NcSignalAction;
#endif
