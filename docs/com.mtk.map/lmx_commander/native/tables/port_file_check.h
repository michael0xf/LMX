#ifndef NC_PORT_FILE_CHECK_H
#define NC_PORT_FILE_CHECK_H
#include <sys/resource.h>
#include <signal.h>
/* Exercise a real short write, even when the runner has elevated privileges. */
static int nc_tf_limit(int enable) {
    static struct rlimit original;
    static void (*saved)(int);
    if (!enable) {
        int ok=!setrlimit(RLIMIT_FSIZE,&original);
        return signal(SIGXFSZ,saved)!=SIG_ERR && ok;
    }
    if (getrlimit(RLIMIT_FSIZE,&original)) return 0;
    struct rlimit small=original;
    small.rlim_cur=4;
    saved=signal(SIGXFSZ,SIG_IGN);
    if (saved==SIG_ERR) return 0;
    if (!setrlimit(RLIMIT_FSIZE,&small)) return 1;
    signal(SIGXFSZ,saved);
    return 0;
}
#endif
