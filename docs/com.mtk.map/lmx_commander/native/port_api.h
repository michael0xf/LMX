#ifndef LMX_COMMANDER_PORT_API_H
#define LMX_COMMANDER_PORT_API_H
#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <sys/stat.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>
typedef struct stat NcApiStat;
typedef struct pollfd NcApiPoll;
typedef struct sockaddr_un NcApiAddress;
#if defined(__APPLE__)
#include <sys/wait.h>
/* Older Darwin SDKs don't expose mkfifoat. Create the FIFO relative to the
   descriptor in a short-lived child. Never change the UI's working directory,
   reopen the name of the parent or follow a replacement symlink. */
static int nc_api_fifo(int dir, const char *name, mode_t mode) {
    int status;
    pid_t got, child = fork();
    if (child < 0) return -1;
    if (!child) _exit(fchdir(dir) == 0 && mkfifo(name, mode) == 0 ? 0 : 1);
    do got = waitpid(child, &status, 0); while (got < 0 && errno == EINTR);
    return got == child && WIFEXITED(status) && WEXITSTATUS(status) == 0 ? 0 : -1;
}
static int nc_api_listener(void) {
    int fd = socket(AF_UNIX, SOCK_STREAM, 0);
    if (fd >= 0 && (fcntl(fd, F_SETFD, FD_CLOEXEC) < 0 ||
                    fcntl(fd, F_SETFL, O_NONBLOCK) < 0)) {
        close(fd);
        return -1;
    }
    return fd;
}
static int nc_api_same_user(int fd) {
    uid_t uid;
    gid_t gid;
    return getpeereid(fd, &uid, &gid) == 0 && uid == geteuid();
}
#else
#define nc_api_fifo mkfifoat
#define nc_api_listener() socket(AF_UNIX, SOCK_STREAM | SOCK_CLOEXEC | SOCK_NONBLOCK, 0)
static int nc_api_same_user(int fd) {
    struct ucred peer;
    socklen_t size = sizeof(peer);
    return getsockopt(fd, SOL_SOCKET, SO_PEERCRED, &peer, &size) == 0 &&
           size == sizeof(peer) && peer.uid == geteuid();
}
#endif
static int nc_api_bind(int fd, NcApiAddress *addr) {
#if defined(__APPLE__)
    addr->sun_len = sizeof(*addr);
#endif
    return bind(fd, (struct sockaddr *)addr, sizeof(*addr));
}
#endif
