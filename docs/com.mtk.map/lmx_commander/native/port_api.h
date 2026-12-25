#ifndef LMX_COMMANDER_PORT_API_H
#define LMX_COMMANDER_PORT_API_H

/* Linux device. One optional owner-only socket on the terminal's event loop.
   No listener, pathname or API client descriptor is inherited across exec. */
#include <errno.h>
#include <fcntl.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <sys/un.h>
#include <time.h>
#include <unistd.h>

static int nc_api_listener = -1, nc_api_client = -1;
static struct sockaddr_un nc_api_address;
static struct stat nc_api_identity;
static struct timespec nc_api_connected;

/* Some hosts cannot create AF_UNIX sockets. A private pair of named
   pipes is an explicit alternative. One writer/reader at a time. */
#include <poll.h>
#include <signal.h>
static int nc_api_dir = -1, nc_api_input = -1, nc_api_output = -1;
static int nc_api_active;
static struct stat nc_api_parent_id, nc_api_in_id, nc_api_out_id;

static int nc_api_same(const struct stat *a, const struct stat *b)
{
    return a->st_ino == b->st_ino && a->st_dev == b->st_dev;
}

static void nc_api_unpipe(const char *name, const struct stat *entry)
{
    struct stat now;
    if (fstatat(nc_api_dir, name, &now, AT_SYMLINK_NOFOLLOW) == 0 &&
        S_ISFIFO(now.st_mode) && nc_api_same(entry, &now)) unlinkat(nc_api_dir, name, 0);
}

static void nc_api_pipes_close(void)
{
    struct stat now;
    const char *path = getenv("LMX_COMMANDER_PIPE");
    if (nc_api_dir < 0) return;
    if (nc_api_input >= 0) close(nc_api_input);
    if (nc_api_output >= 0) close(nc_api_output);
    nc_api_input = nc_api_output = -1;
    nc_api_unpipe("request", &nc_api_in_id);
    nc_api_unpipe("reply", &nc_api_out_id);
    if (path && lstat(path, &now) == 0 && S_ISDIR(now.st_mode) &&
        nc_api_same(&now, &nc_api_parent_id)) rmdir(path);
    close(nc_api_dir);
    nc_api_dir = -1;
    nc_api_active = 0;
}

static int nc_api_mkpipe(const char *name, struct stat *entry)
{
    return mkfifoat(nc_api_dir, name, 0600) == 0 &&
           fstatat(nc_api_dir, name, entry, AT_SYMLINK_NOFOLLOW) == 0 &&
           S_ISFIFO(entry->st_mode) && entry->st_uid == geteuid() &&
           (entry->st_mode & 0777) == 0600;
}

static int nc_api_pipe_fd(const char *name, const struct stat *entry, int flags)
{
    struct stat now;
    int fd = openat(nc_api_dir, name, flags | O_NONBLOCK | O_CLOEXEC | O_NOFOLLOW);
    if (fd < 0) return -1;
    if (fstat(fd, &now) < 0 || !S_ISFIFO(now.st_mode) ||
        now.st_uid != geteuid() || (now.st_mode & 0777) != 0600 ||
        !nc_api_same(&now, entry)) {
        close(fd);
        errno = EINVAL;
        return -1;
    }
    return fd;
}

static int nc_api_pipes_open(const char *path)
{
    mode_t old;
    int ok;
    if (*path != '/' || mkdir(path, 0700) < 0) return -1;
    nc_api_dir = open(path, O_RDONLY | O_DIRECTORY | O_CLOEXEC | O_NOFOLLOW);
    if (nc_api_dir < 0) return -1;
    memset(&nc_api_in_id, 0, sizeof(nc_api_in_id));
    memset(&nc_api_out_id, 0, sizeof(nc_api_out_id));
    if (fstat(nc_api_dir, &nc_api_parent_id) < 0 ||
        nc_api_parent_id.st_uid != geteuid() ||
        (nc_api_parent_id.st_mode & 0777) != 0700) {
        close(nc_api_dir);
        nc_api_dir = -1;
        return -1;
    }
    old = umask(0077);
    ok = nc_api_mkpipe("request", &nc_api_in_id) && nc_api_mkpipe("reply", &nc_api_out_id);
    umask(old);
    if (!ok || (nc_api_input = nc_api_pipe_fd("request", &nc_api_in_id, O_RDONLY)) < 0) {
        nc_api_pipes_close();
        return -1;
    }
    return 1;
}

static int nc_api_pipe_send(const char *buffer, int size)
{
    struct sigaction ignore, saved;
    ssize_t n;
    int retry;
    if (nc_api_output < 0) {
        nc_api_output = nc_api_pipe_fd("reply", &nc_api_out_id, O_WRONLY);
        if (nc_api_output < 0) return errno == ENXIO ? 0 : -2;
    }
    ignore.sa_handler = SIG_IGN;
    ignore.sa_flags = 0;
    sigemptyset(&ignore.sa_mask);
    if (sigaction(SIGPIPE, &ignore, &saved) < 0) return -2;
    n = write(nc_api_output, buffer, (size_t)size);
    retry = errno == EINTR || errno == EAGAIN || errno == EWOULDBLOCK;
    sigaction(SIGPIPE, &saved, NULL);
    if (n < 0 && retry) return 0;
    return n > 0 ? (int)n : -2;
}

static int nc_api_prepare(int fd)
{
    int flags = fcntl(fd, F_GETFL);
    return flags >= 0 && fcntl(fd, F_SETFD, FD_CLOEXEC) == 0 &&
           fcntl(fd, F_SETFL, flags | O_NONBLOCK) == 0;
}

static void nc_api_drop(void)
{
    if (nc_api_dir >= 0 && nc_api_active) {
        /* Detach the reader before acknowledging EOF on the reply. */
        close(nc_api_input);
        nc_api_input = nc_api_pipe_fd("request", &nc_api_in_id, O_RDONLY);
        if (nc_api_output >= 0) close(nc_api_output);
        nc_api_output = -1;
        nc_api_active = 0;
        if (nc_api_input < 0) nc_api_pipes_close();
    }
    if (nc_api_client >= 0) close(nc_api_client);
    nc_api_client = -1;
}

static void nc_api_close(void)
{
    struct stat now;
    nc_api_pipes_close();
    nc_api_drop();
    if (nc_api_listener < 0) return;
    close(nc_api_listener);
    nc_api_listener = -1;
    if (lstat(nc_api_address.sun_path, &now) == 0 && S_ISSOCK(now.st_mode) &&
        now.st_dev == nc_api_identity.st_dev && now.st_ino == nc_api_identity.st_ino)
        unlink(nc_api_address.sun_path);
}

/* 0 disabled, 1 listening, -1 refused. Never take over an occupied path. */
static int nc_api_open(void)
{
    const char *path = getenv("LMX_COMMANDER_SOCKET");
    mode_t old;
    int fd, code;
    const char *pipes = getenv("LMX_COMMANDER_PIPE");
    if (nc_api_listener >= 0 || nc_api_dir >= 0) return 1;
    if (pipes && *pipes) return path && *path ? -1 : nc_api_pipes_open(pipes);
    if (!path || !*path) return 0;
    if (*path != '/' || strlen(path) >= sizeof(nc_api_address.sun_path)) return -1;
    fd = socket(AF_UNIX, SOCK_STREAM, 0);
    if (fd < 0) return -1;
    if (!nc_api_prepare(fd)) { close(fd); return -1; }
    memset(&nc_api_address, 0, sizeof(nc_api_address));
    nc_api_address.sun_family = AF_UNIX;
    strcpy(nc_api_address.sun_path, path);
    old = umask(0177);
    code = bind(fd, (struct sockaddr *)&nc_api_address, sizeof(nc_api_address));
    umask(old);
    if (code < 0 || lstat(path, &nc_api_identity) < 0 ||
        !S_ISSOCK(nc_api_identity.st_mode) || nc_api_identity.st_uid != geteuid() ||
        (nc_api_identity.st_mode & 0077)) {
        close(fd);
        return -1;
    }
    nc_api_listener = fd;
    if (listen(fd, 8) < 0) { nc_api_close(); return -1; }
    return 1;
}

static int nc_api_accepted(void)
{
    struct ucred peer;
    struct timespec now;
    socklen_t n = sizeof(peer);
    if (nc_api_listener < 0 && nc_api_dir < 0) return 0;
    if (nc_api_client >= 0 || nc_api_active) {
        if (clock_gettime(CLOCK_MONOTONIC, &now) == 0 &&
            now.tv_sec - nc_api_connected.tv_sec <= 4) return 1;
        nc_api_drop();
        return -1;
    }
    if (nc_api_dir >= 0) {
        struct pollfd p;
        p.fd = nc_api_input;
        p.events = POLLIN;
        if (poll(&p, 1, 0) <= 0 || !(p.revents & POLLIN)) return 0;
        if (clock_gettime(CLOCK_MONOTONIC, &nc_api_connected) != 0) return -1;
        nc_api_active = 1;
        return 1;
    }
    nc_api_client = accept(nc_api_listener, NULL, NULL);
    if (nc_api_client < 0) return 0;
    if (!nc_api_prepare(nc_api_client) ||
        getsockopt(nc_api_client, SOL_SOCKET, SO_PEERCRED, &peer, &n) < 0 ||
        n != sizeof(peer) || peer.uid != geteuid() ||
        clock_gettime(CLOCK_MONOTONIC, &nc_api_connected) < 0) {
        nc_api_drop();
        return -1;
    }
    return 1;
}

/* Nonblocking. 0 = try later, -1 = EOF, -2 = failed. */
static int nc_api_read(char *buffer, int size)
{
    ssize_t n = nc_api_dir >= 0 ? read(nc_api_input, buffer, (size_t)size)
                               : recv(nc_api_client, buffer, (size_t)size, 0);
    if (n > 0) return (int)n;
    if (n == 0) return -1;
    if (errno == EAGAIN || errno == EWOULDBLOCK || errno == EINTR) return 0;
    return -2;
}
static int nc_api_write(const char *buffer, int size)
{
    ssize_t n;
    if (nc_api_dir >= 0) return nc_api_pipe_send(buffer, size);
    n = send(nc_api_client, buffer, (size_t)size, MSG_NOSIGNAL);
    if (n > 0) return (int)n;
    if (n < 0 && (errno == EAGAIN || errno == EWOULDBLOCK || errno == EINTR)) return 0;
    return -2;
}
#endif
