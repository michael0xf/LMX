/* WASI lacks several POSIX names the generated kernel C still includes.
   Missing calls refuse at run time; the kernel text itself stays unchanged. */
#ifndef LMX_WASI_COMPAT_H
#define LMX_WASI_COMPAT_H
#ifndef _WASI_EMULATED_MMAN
#define _WASI_EMULATED_MMAN
#endif
#ifndef _WASI_EMULATED_SIGNAL
#define _WASI_EMULATED_SIGNAL
#endif
#ifndef _WASI_EMULATED_PROCESS_CLOCKS
#define _WASI_EMULATED_PROCESS_CLOCKS
#endif
#include <sys/types.h>
#ifndef _SIGINFO_T_DECLARED
typedef struct {
    int si_signo;
    int si_code;
    int si_errno;
    pid_t si_pid;
} siginfo_t;
#define _SIGINFO_T_DECLARED
#endif
pid_t fork(void);
int dup2(int from, int to);
unsigned alarm(unsigned seconds);
pid_t waitpid(pid_t pid, int *status, int options);
#endif
