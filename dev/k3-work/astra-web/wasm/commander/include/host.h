#ifndef LMX_COMMANDER_WASI_HOST_H
#define LMX_COMMANDER_WASI_HOST_H
#ifndef __wasi__
#error "Only use this header when targeting WASI."
#endif
#include <errno.h>
#include <fcntl.h>
#include <pthread.h>
#include <sched.h>
#include <signal.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <unistd.h>

/* POSIX interfaces referenced by the shared graph but absent in preview 1.
   Declarations alone never satisfy the link. Keep unresolved services visible
   to the build until the platform supplies their implementations. */
typedef struct nc_siginfo siginfo_t;
struct sigaction {
    void (*sa_handler)(int);
    sigset_t sa_mask;
    int sa_flags;
};
static inline int sigemptyset(sigset_t *set) {
    *set = (sigset_t){0};
    return 0;
}
int sigaction(int, const struct sigaction *, struct sigaction *);
int kill(pid_t, int);
unsigned alarm(unsigned);

pid_t fork(void);
int pipe(int [2]);
int dup2(int, int);
int execl(const char *, const char *, ...);
int execv(const char *, char *const []);
pid_t setsid(void);
pid_t getpgrp(void);
pid_t tcgetpgrp(int);
int posix_openpt(int);
int grantpt(int);
int unlockpt(int);
char *ptsname(int);

uid_t geteuid(void);
mode_t umask(mode_t);
int mkfifoat(int, const char *, mode_t);
#include "../fs/commander_fs.h"
int socket(int, int, int);
int bind(int, const struct sockaddr *, socklen_t);
int connect(int, const struct sockaddr *, socklen_t);
int listen(int, int);
int sched_get_priority_min(int);
int sched_get_priority_max(int);
int pthread_attr_getschedparam(const pthread_attr_t *, struct sched_param *);
int pthread_attr_setschedparam(pthread_attr_t *, const struct sched_param *);

/* These request numbers belong to the guest. They do not describe host
   descriptors or get forwarded verbatim to a host operating system. */
#define SO_ERROR 4
#define SO_PEERCRED 17
#define MSG_NOSIGNAL 0x4000
#define TIOCSCTTY 0x540E
#define TIOCSWINSZ 0x5414
#define F_DUPFD_CLOEXEC 1030
#endif
