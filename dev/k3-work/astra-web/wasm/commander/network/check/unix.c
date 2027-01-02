/* Use the same listener, wrappers and credential check as native/api.lm2. */
#include "port_api.h"
#define CHECK(expr) do { if (!(expr)) { \
    fprintf(stderr, "AF_UNIX test at line %d failed: %s (%s)\n", __LINE__, #expr, strerror(errno)); return 1; \
} } while (0)

int main(int argc, char **argv) {
    NcApiAddress addr = { .sun_family = AF_UNIX };
    CHECK(argc == 2 && strlen(argv[1]) < sizeof addr.sun_path);
    strcpy(addr.sun_path, argv[1]);
    int listener = nc_api_listener();
    if (listener < 0 && errno == EPERM) {
        fputs("Commander AF_UNIX test blocked. The host denied socket creation (EPERM).\n", stderr);
        return 77;
    }
    CHECK(listener >= 0);
    int rc = nc_api_bind(listener, &addr);
    if (rc < 0 && errno == EPERM) {
        fputs("Commander AF_UNIX test blocked. The host denied the local listener (EPERM).\n", stderr);
        return 77;
    }
    CHECK(!rc);
    NcApiStat st;
    CHECK(!lstat(addr.sun_path, &st));
    CHECK(S_ISSOCK(st.st_mode) && (st.st_mode & 0777) == 0600 && st.st_uid == geteuid());
    CHECK(!listen(listener, 8));
    CHECK(accept(listener, NULL, NULL) == -1 && errno == EAGAIN);
    int fd = nc_api_listener();
    CHECK(fd >= 0);
    CHECK(!connect(fd, (struct sockaddr *)&addr, sizeof addr) || errno == EINPROGRESS);
    struct pollfd item = {.fd = listener, .events = POLLIN};
    CHECK(poll(&item, 1, 1000) == 1 && item.revents & POLLIN);
    int peer = accept(listener, NULL, NULL);
    CHECK(peer >= 0);
    CHECK(!fcntl(peer, F_SETFD, FD_CLOEXEC) && !fcntl(peer, F_SETFL, O_NONBLOCK));
    CHECK(nc_api_same_user(peer));
    struct ucred ids;
    socklen_t len = sizeof ids;
    CHECK(!getsockopt(fd, SOL_SOCKET, SO_PEERCRED, &ids, &len) && ids.pid == getpid());
    int err;
    len = sizeof err;
    CHECK(!getsockopt(fd, SOL_SOCKET, SO_ERROR, &err, &len) && !err);
    char buf[16];
    CHECK(recv(fd, buf, sizeof buf, 0) == -1 && errno == EAGAIN);
    CHECK(send(fd, "ping", 4, MSG_NOSIGNAL) == 4);
    item.fd = peer;
    CHECK(poll(&item, 1, 1000) == 1 && item.revents & POLLIN);
    CHECK(read(peer, buf, sizeof buf) == 4 && !memcmp(buf, "ping", 4));
    CHECK(write(peer, "pong", 4) == 4);
    item.fd = fd;
    CHECK(poll(&item, 1, 1000) == 1 && item.revents & POLLIN);
    CHECK(recv(fd, buf, sizeof buf, 0) == 4 && !memcmp(buf, "pong", 4));
    CHECK(!close(peer));
    CHECK(poll(&item, 1, 1000) == 1 && item.revents & (POLLIN|POLLHUP));
    CHECK(!recv(fd, buf, sizeof buf, 0));
    CHECK(!close(fd) && !close(listener));
    CHECK(!unlink(addr.sun_path) || errno == ENOENT);
    puts("Commander AF_UNIX: 0600, SO_PEERCRED, flags, poll, request/reply, EOF and cleanup passed");
    return 0;
}
