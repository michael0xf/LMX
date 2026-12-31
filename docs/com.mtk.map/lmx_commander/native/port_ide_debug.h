#ifndef NC_PORT_IDE_DEBUG_H
#define NC_PORT_IDE_DEBUG_H
/* One IDE run, one local NcApi request per connection. Only the UI thread
   advances the client. The command line names the endpoint, never the text. */
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#ifdef _WIN32
#include <windows.h>
static int nc_win_random16(void *bytes);
#else
#include <time.h>
#include <port_api.h>
#include <port_data.h>
enum { NC_DBG_DIR_SIZE = 8192 };
#endif

static int nc_dbg_token(const char *s) {
    size_t n;
    if (!s || s[0] != '-' || s[1] != 'd') return 0;
    n = strspn(s + 2, "0123456789");
    if (!n || n > 20 || s[2+n] != ':') return 0;
    s += 3+n;
#ifdef _WIN32
    return strlen(s) == 32 && strspn(s, "0123456789abcdef") == 32;
#else
    return strlen(s) == 7 && (s[0] == 's' || s[0] == 'p') &&
           strspn(s, "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") == 7;
#endif
}

typedef struct {
    char token[64];
#ifdef _WIN32
    char path[80];
#else
    char dir[NC_DBG_DIR_SIZE], path[NC_DBG_DIR_SIZE + sizeof("/api") - 1];
    int pipes;
#endif
} NcDbgRun;
static NcDbgRun nc_dbg_pending, nc_dbg_active;
static const char *nc_dbg_reason = "";
static struct {
    char request[16384], response[262144];
    size_t length, sent, used;
    uint32_t start;
    int status;
} nc_dbg_wire;

#ifdef _WIN32
static HANDLE nc_dbg_fd = INVALID_HANDLE_VALUE;
static uint32_t nc_dbg_clock(void) { return GetTickCount(); }
static void nc_dbg_drop(void) {
    if (nc_dbg_fd != INVALID_HANDLE_VALUE) CloseHandle(nc_dbg_fd);
    nc_dbg_fd = INVALID_HANDLE_VALUE;
}
#else
static int nc_dbg_fd = -1, nc_dbg_reader = -1, nc_dbg_connecting;
/* Both processes derive the same absolute name. Only the six-character
   mkdtemp suffix crosses exec, even when the edited file lives elsewhere. */
static int nc_dbg_directory(char *path, const char *suffix) {
    if (!nc_data_dir(path, NC_DBG_DIR_SIZE)) return 0;
    size_t used = strlen(path), room = NC_DBG_DIR_SIZE - used;
    int n = snprintf(path + used, room, "/lmx-ide-%s", suffix);
    return n > 0 && (size_t)n < room;
}
static uint32_t nc_dbg_clock(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (uint32_t)t.tv_sec * 1000u + (uint32_t)t.tv_nsec / 1000000u;
}
static void nc_dbg_drop(void) {
    if (nc_dbg_fd >= 0) close(nc_dbg_fd);
    if (nc_dbg_reader >= 0) close(nc_dbg_reader);
    nc_dbg_fd = nc_dbg_reader = -1;
    nc_dbg_connecting = 0;
}
#endif

static void nc_dbg_release(NcDbgRun *run) {
#ifndef _WIN32
    if (run->dir[0]) {
        if (run->pipes) {
            int dir = open(run->path, O_RDONLY | O_DIRECTORY | O_CLOEXEC | O_NOFOLLOW);
            if (dir >= 0) {
                unlinkat(dir, "request", 0);
                unlinkat(dir, "reply", 0);
                close(dir);
                rmdir(run->path);
            }
        } else unlink(run->path);
        rmdir(run->dir);
    }
#endif
    memset(run, 0, sizeof(*run));
}
static void nc_dbg_cancel(void) { nc_dbg_release(&nc_dbg_pending); }
static void nc_dbg_retire(void) {
    nc_dbg_drop();
    nc_dbg_release(&nc_dbg_active);
    nc_dbg_wire.length = nc_dbg_wire.used = 0;
    nc_dbg_wire.status = 0;
}
static void nc_dbg_close(void) {
    nc_dbg_cancel();
    nc_dbg_retire();
}
static void nc_dbg_commit(void) {
    if (!nc_dbg_pending.token[0]) return;
    nc_dbg_retire();
    nc_dbg_active = nc_dbg_pending;
    memset(&nc_dbg_pending, 0, sizeof(nc_dbg_pending));
}
static char *nc_dbg_prepare(size_t n) {
    NcDbgRun *run = &nc_dbg_pending;
    const char *id;
    nc_dbg_cancel();
#ifdef _WIN32
    unsigned char bytes[16];
    char hex[33];
    int i;
    if (!nc_win_random16(bytes)) {
        nc_dbg_reason = "Cannot create a private debugger pipe name";
        return NULL;
    }
    for (i = 0; i < 16; ++i) sprintf(hex + 2*i, "%02x", (unsigned)bytes[i]);
    id = hex;
    snprintf(run->path, sizeof(run->path), "\\\\.\\pipe\\LMX-ide-%s", id);
#else
    /* Some local hosts do not provide AF_UNIX. Select the existing NcApi
       FIFO endpoint there, before the child starts, never during a call. */
    char label[8];
    int probe = nc_api_listener();
    if (probe >= 0) close(probe);
    else if (errno == EPERM || errno == EACCES || errno == EAFNOSUPPORT) run->pipes = 1;
    else {
        nc_dbg_reason = "Cannot create debugger socket";
        return NULL;
    }
    if (!nc_dbg_directory(run->dir, "XXXXXX") || !mkdtemp(run->dir)) {
        run->dir[0] = 0;
        nc_dbg_reason = "Cannot create a private debugger directory";
        return NULL;
    }
    snprintf(run->path, sizeof(run->path), "%.*s/api", (int)sizeof(run->dir) - 1, run->dir);
    /* AF_UNIX limits the name by byte count. FIFO paths may be longer. */
    if (strlen(run->path) >= sizeof(((NcApiAddress *)0)->sun_path)) run->pipes = 1;
    label[0] = run->pipes ? 'p' : 's';
    strcpy(label + 1, run->dir + strlen(run->dir) - 6);
    id = label;
#endif
    snprintf(run->token, sizeof(run->token), "-d%llu:%s", (unsigned long long)n, id);
    return run->token;
}

/* Called only after exec, before the owner opens NcApi. */
static int nc_dbg_child(const char *token) {
    const char *id;
    if (!nc_dbg_token(token)) return 0;
    id = strchr(token, ':') + 1;
#ifdef _WIN32
    char path[80];
    snprintf(path, sizeof(path), "LMX_COMMANDER_PIPE=ide-%s", id);
    return !_putenv("LMX_COMMANDER_SOCKET=") && !_putenv(path);
#else
    struct stat st;
    char path[sizeof nc_dbg_pending.path];
    if (!nc_dbg_directory(path, id + 1)) return 0;
    if (lstat(path, &st) || !S_ISDIR(st.st_mode) || st.st_uid != geteuid() ||
        (st.st_mode & 0777) != 0700) return 0;
    strcat(path, "/api");
    if (*id == 'p')
        return !unsetenv("LMX_COMMANDER_SOCKET") && !setenv("LMX_COMMANDER_PIPE", path, 1);
    return !unsetenv("LMX_COMMANDER_PIPE") && !setenv("LMX_COMMANDER_SOCKET", path, 1);
#endif
}

static const char *nc_dbg_error(void) { return nc_dbg_reason; }
static const char *nc_dbg_reply(void) {
    return nc_dbg_wire.status == 1 ? nc_dbg_wire.response : "";
}
static int nc_dbg_send(const char *request) {
    size_t n = request ? strlen(request) : 0;
    if (!nc_dbg_active.token[0]) nc_dbg_reason = "No debugger session";
    else if (nc_dbg_wire.length) nc_dbg_reason = "A debugger request is pending";
    else if (!n || n >= sizeof(nc_dbg_wire.request)) nc_dbg_reason = "Invalid debugger request size";
    else {
        memcpy(nc_dbg_wire.request, request, n);
        nc_dbg_wire.length = n;
        nc_dbg_wire.sent = nc_dbg_wire.used = 0;
        nc_dbg_wire.start = nc_dbg_clock();
        nc_dbg_wire.status = 0;
        nc_dbg_reason = "";
        return 1;
    }
    return 0;
}
static int nc_dbg_finish(const char *error) {
    nc_dbg_drop();
    nc_dbg_wire.length = 0;
    nc_dbg_reason = error ? error : "";
    nc_dbg_wire.response[nc_dbg_wire.used] = 0;
    nc_dbg_wire.status = error ? -1 : 1;
    return nc_dbg_wire.status;
}

#ifndef _WIN32
static int nc_dbg_pipes(void) {
    struct stat st;
    int dir;
    if (nc_dbg_fd >= 0 || (nc_dbg_reader >= 0 && nc_dbg_wire.sent)) return 1;
    dir = open(nc_dbg_active.path, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (dir < 0) return errno == ENOENT ? 0 : -1;
    if (nc_dbg_reader < 0)
        nc_dbg_reader = openat(dir, "reply", O_RDONLY | O_NONBLOCK | O_NOFOLLOW | O_CLOEXEC);
    if (nc_dbg_reader >= 0)
        nc_dbg_fd = openat(dir, "request", O_WRONLY | O_NONBLOCK | O_NOFOLLOW | O_CLOEXEC);
    int err = errno;
    close(dir);
    if (nc_dbg_fd < 0) return err == ENOENT || err == ENXIO || err == EINTR ? 0 : -1;
    if (fstat(nc_dbg_fd, &st) || !S_ISFIFO(st.st_mode) || st.st_uid != geteuid() ||
        fstat(nc_dbg_reader, &st) || !S_ISFIFO(st.st_mode) || st.st_uid != geteuid()) return -1;
    return 1;
}

static int nc_dbg_connect(void) {
    int err = 0;
    if (nc_dbg_fd < 0) {
        NcApiAddress addr;
        memset(&addr, 0, sizeof(addr));
        addr.sun_family = AF_UNIX;
        size_t length = strlen(nc_dbg_active.path);
        if (length >= sizeof addr.sun_path) return -1;
        memcpy(addr.sun_path, nc_dbg_active.path, length + 1);
        nc_dbg_fd = nc_api_listener();
        if (nc_dbg_fd < 0) return -1;
#ifdef __APPLE__
        int one = 1;
        addr.sun_len = sizeof(addr);
        if (setsockopt(nc_dbg_fd, SOL_SOCKET, SO_NOSIGPIPE, &one, sizeof(one))) return -1;
#endif
        if (connect(nc_dbg_fd, (struct sockaddr *)&addr, sizeof(addr))) {
            err = errno;
            if (err == EINPROGRESS) { nc_dbg_connecting = 1; return 0; }
        }
    } else if (nc_dbg_connecting) {
        struct pollfd p = {nc_dbg_fd, POLLOUT, 0};
        socklen_t size = sizeof(err);
        int ready = poll(&p, 1, 0);
        if (!ready || (ready < 0 && errno == EINTR)) return 0;
        if (ready < 0 || getsockopt(nc_dbg_fd, SOL_SOCKET, SO_ERROR, &err, &size)) return -1;
        nc_dbg_connecting = 0;
    } else return 1;
    /* The child reads its snapshot before starting the listener. Retry
       only before the first byte. A command may already have taken effect. */
    if (err == ENOENT || err == ECONNREFUSED || err == EAGAIN || err == EINTR) {
        nc_dbg_drop();
        return 0;
    }
    return !err && nc_api_same_user(nc_dbg_fd) ? 1 : -1;
}
#endif

static int nc_dbg_poll(void) {
    size_t left, room;
    if (!nc_dbg_wire.length) return nc_dbg_wire.status;
    if (nc_dbg_clock() - nc_dbg_wire.start >= 10000u)
        return nc_dbg_finish("Debugger request timed out");
    left = nc_dbg_wire.length - nc_dbg_wire.sent;
    room = sizeof(nc_dbg_wire.response) - nc_dbg_wire.used;
#ifdef _WIN32
    DWORD count = 0, mode = PIPE_READMODE_MESSAGE | PIPE_NOWAIT;
    if (nc_dbg_fd == INVALID_HANDLE_VALUE) {
        nc_dbg_fd = CreateFileA(nc_dbg_active.path, GENERIC_READ | GENERIC_WRITE,
                               0, NULL, OPEN_EXISTING, 0, NULL);
        if (nc_dbg_fd == INVALID_HANDLE_VALUE) {
            DWORD error = GetLastError();
            if (error == ERROR_FILE_NOT_FOUND || error == ERROR_PIPE_BUSY) return 0;
            return nc_dbg_finish("Cannot open debugger pipe");
        }
        if (!SetNamedPipeHandleState(nc_dbg_fd, &mode, NULL, NULL))
            return nc_dbg_finish("Cannot configure debugger pipe");
    }
    if (left) {
        if (!WriteFile(nc_dbg_fd, nc_dbg_wire.request + nc_dbg_wire.sent, (DWORD)left, &count, NULL))
            return nc_dbg_finish("Cannot send debugger request");
        nc_dbg_wire.sent += count;
        return 0;
    }
    /* The server writes one message and waits for the reader to close. */
    if (!ReadFile(nc_dbg_fd, nc_dbg_wire.response + nc_dbg_wire.used, (DWORD)room, &count, NULL)) {
        DWORD error = GetLastError();
        if (error == ERROR_NO_DATA) return 0;
        if (error != ERROR_MORE_DATA) return nc_dbg_finish("Cannot read debugger pipe");
        if (count >= room) return nc_dbg_finish("Debugger reply too large");
        nc_dbg_wire.used += count;
        return 0;
    }
#else
    ssize_t count;
    int ready = nc_dbg_active.pipes ? nc_dbg_pipes() : nc_dbg_connect();
    if (ready < 0) return nc_dbg_finish("Cannot connect to debugger");
    if (!ready) return 0;
    if (left) {
#ifdef __APPLE__
        int flags = 0;
#else
        int flags = MSG_NOSIGNAL;
#endif
        /* As in NcEndpoint, Commander ignores SIGPIPE in its UI process. */
        count = nc_dbg_active.pipes ? write(nc_dbg_fd, nc_dbg_wire.request + nc_dbg_wire.sent, left)
                                   : send(nc_dbg_fd, nc_dbg_wire.request + nc_dbg_wire.sent, left, flags);
    } else {
        count = nc_dbg_active.pipes ? read(nc_dbg_reader, nc_dbg_wire.response + nc_dbg_wire.used, room)
                                   : recv(nc_dbg_fd, nc_dbg_wire.response + nc_dbg_wire.used, room, 0);
        if (nc_dbg_active.pipes && !count && !nc_dbg_wire.used) return 0;
    }
    if (count < 0) {
        if (errno == EAGAIN || errno == EWOULDBLOCK || errno == EINTR) return 0;
        return nc_dbg_finish("Debugger connection failed");
    }
    if (left) {
        nc_dbg_wire.sent += count;
        if (nc_dbg_active.pipes && (size_t)count == left) {
            close(nc_dbg_fd);
            nc_dbg_fd = -1;
        }
        return 0;
    }
#endif
    if ((size_t)count >= room) return nc_dbg_finish("Debugger reply too large");
    nc_dbg_wire.used += count;
#ifndef _WIN32
    if (count) return 0; /* NcApi closes the accepted socket after the reply. */
#endif
    if (!nc_dbg_wire.used || nc_dbg_wire.response[nc_dbg_wire.used - 1] != '\n' ||
        memchr(nc_dbg_wire.response, 0, nc_dbg_wire.used))
        return nc_dbg_finish("Incomplete debugger reply");
    return nc_dbg_finish(NULL);
}
#endif
