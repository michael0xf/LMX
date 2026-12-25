/* Linux descriptor port. Negative results are errno values. All traversal,
 * retries, transitions and decisions about ownership live in operations.lm2. */
#ifndef LMX_COMMANDER_PORT_OPERATIONS_H
#define LMX_COMMANDER_PORT_OPERATIONS_H
#include <dirent.h>
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

typedef struct CmdFsPath {
    struct CmdFsPath *up;
    int src, dst;
    DIR *scan;
    char source[256], target[256];
    struct stat entry;
} CmdFsPath;

typedef struct CmdFsFile {
    int input, output;
    char work[64];
    struct stat entry;
} CmdFsFile;

static CmdFsPath *cmd_fs_new(void) {
    CmdFsPath *p = calloc(1, sizeof(*p));
    if (p) p->src = p->dst = -1;
    return p;
}

static CmdFsPath *cmd_fs_close(CmdFsPath *p) {
    CmdFsPath *up = p->up;
    if (p->scan) closedir(p->scan);
    else if (p->src >= 0) close(p->src);
    if (p->dst >= 0) close(p->dst);
    free(p);
    return up;
}

static int cmd_fs_opendir(int parent, const char *name) {
    int fd = openat(parent, name, O_RDONLY | O_DIRECTORY | O_CLOEXEC | O_NOFOLLOW);
    return fd < 0 ? -errno : fd;
}

/* Refuse roots, dot components and symlink ancestors, including the last
 * parent. Keep descriptors pinned when the displayed directory changes. */
static int cmd_fs_path(CmdFsPath *p, int destination, const char *path) {
    char *name = destination ? p->target : p->source;
    int fd;
    if (!path || *path != '/') return -EINVAL;
    fd = cmd_fs_opendir(AT_FDCWD, "/");
    if (fd < 0) return fd;
    for (;;) {
        size_t n;
        while (*path == '/') ++path;
        n = strcspn(path, "/");
        if (!n || n > 255 || (n == 1 && *path == '.') ||
            (n == 2 && path[0] == '.' && path[1] == '.')) {
            close(fd);
            return n > 255 ? -ENAMETOOLONG : -EINVAL;
        }
        memcpy(name, path, n);
        name[n] = 0;
        path += n;
        if (!*path) break;
        {
            int next = cmd_fs_opendir(fd, name);
            close(fd);
            if (next < 0) return next;
            fd = next;
        }
    }
    if (destination) p->dst = fd;
    else p->src = fd;
    return 0;
}

static int cmd_fs_id(const struct stat *a, const struct stat *b) {
    return a->st_dev == b->st_dev && a->st_ino == b->st_ino;
}

static int cmd_fs_stat(CmdFsPath *p) {
    struct stat *s = &p->entry;
    if (fstatat(p->src, p->source, s, AT_SYMLINK_NOFOLLOW) < 0) return -errno;
    if (p->up && s->st_dev != p->up->entry.st_dev) return -EXDEV;
    return S_ISREG(s->st_mode) ? 1 : S_ISDIR(s->st_mode) ? 2 : 3;
}

static int cmd_fs_same(CmdFsPath *p, int contents) {
    struct stat s;
    if (fstatat(p->src, p->source, &s, AT_SYMLINK_NOFOLLOW) < 0) return -errno;
    if (!cmd_fs_id(&p->entry, &s)) return -ESTALE;
    if (contents && (s.st_size != p->entry.st_size ||
        s.st_ctim.tv_sec != p->entry.st_ctim.tv_sec ||
        s.st_ctim.tv_nsec != p->entry.st_ctim.tv_nsec)) return -ESTALE;
    return 0;
}

static int cmd_fs_contains(const struct stat *top, int child) {
    struct stat here, parent;
    int cur, next;
    if (fstat(child, &here) < 0) return -errno;
    cur = child;
    for (;;) {
        if (cmd_fs_id(top, &here)) {
            if (cur != child) close(cur);
            return -EINVAL;
        }
        next = cmd_fs_opendir(cur, "..");
        if (cur != child) close(cur);
        if (next < 0) return next;
        if (fstat(next, &parent) < 0) {
            int e = errno;
            close(next);
            return -e;
        }
        if (cmd_fs_id(&parent, &here)) { close(next); return 0; }
        cur = next;
        here = parent;
    }
}

static int cmd_fs_overlap(CmdFsPath *p) {
    struct stat target;
    int rc = cmd_fs_contains(&p->entry, p->dst);
    if (rc) return rc;
    if (fstatat(p->dst, p->target, &target, AT_SYMLINK_NOFOLLOW) < 0)
        return errno == ENOENT ? 0 : -errno;
    if (cmd_fs_id(&p->entry, &target)) return -EINVAL;
    return S_ISDIR(target.st_mode) ? cmd_fs_contains(&target, p->src) : 0;
}

static int cmd_fs_scan(CmdFsPath *child, CmdFsPath *p) {
    struct stat s;
    int fd = cmd_fs_opendir(p->src, p->source);
    if (fd < 0) return fd;
    child->src = fd;
    if (fstat(fd, &s) < 0) return -errno;
    if (!cmd_fs_id(&p->entry, &s)) return -ESTALE;
    child->scan = fdopendir(fd);
    return child->scan ? 0 : -errno;
}

static int cmd_fs_next(CmdFsPath *p) {
    struct dirent *item;
    do {
        errno = 0;
        item = readdir(p->scan);
        if (!item) return -errno;
    } while (!strcmp(item->d_name, ".") || !strcmp(item->d_name, ".."));
    if (strlen(item->d_name) >= sizeof(p->source)) return -ENAMETOOLONG;
    strcpy(p->source, item->d_name);
    strcpy(p->target, item->d_name);
    return 1;
}

static int cmd_fs_mkdir(CmdFsPath *p) {
    return mkdirat(p->dst, p->target, 0777) == 0 ? 0 : -errno;
}

static int cmd_fs_output_dir(CmdFsPath *child, CmdFsPath *p) {
    struct stat s;
    int fd = cmd_fs_opendir(p->dst, p->target);
    if (fd < 0) return fd == -ENOTDIR || fd == -ELOOP ? -EEXIST : fd;
    child->dst = fd;
    if (fstat(fd, &s) < 0) return -errno;
    return cmd_fs_id(&p->entry, &s) ? -EINVAL : 0;
}

static int cmd_fs_remove(CmdFsPath *p, int directory) {
    int rc = cmd_fs_same(p, !directory);
    if (rc < 0) return rc;
    return unlinkat(p->src, p->source, directory ? AT_REMOVEDIR : 0) < 0 ? -errno : 0;
}

static int cmd_fs_move(CmdFsPath *p) {
    return renameat2(p->src, p->source, p->dst, p->target, RENAME_NOREPLACE) < 0 ? -errno : 0;
}

static int cmd_fs_vacant(CmdFsPath *p) {
    struct stat s;
    if (fstatat(p->dst, p->target, &s, AT_SYMLINK_NOFOLLOW) == 0) return -EEXIST;
    return errno == ENOENT ? 0 : -errno;
}

static int cmd_fs_input(CmdFsPath *p, CmdFsFile *file) {
    struct stat s;
    int fd = openat(p->src, p->source, O_RDONLY | O_NOFOLLOW | O_NONBLOCK | O_CLOEXEC);
    if (fd < 0) return -errno;
    file->input = fd;
    if (fstat(fd, &s) < 0) return -errno;
    return cmd_fs_id(&p->entry, &s) && S_ISREG(s.st_mode) ? 0 : -ESTALE;
}

static int cmd_fs_temp(CmdFsPath *p, CmdFsFile *file) {
    static unsigned long seq;
    int attempts = 128;
    while (attempts--) {
        int fd;
        snprintf(file->work, sizeof(file->work), ".lmx-part-%ld-%lu", (long)getpid(), ++seq);
        if (!strcmp(file->work, p->target)) continue;
        fd = openat(p->dst, file->work, O_WRONLY | O_CREAT | O_EXCL | O_CLOEXEC, 0600);
        if (fd >= 0) {
            file->output = fd;
            if (fstat(fd, &file->entry) == 0) return 0;
            return -errno;
        }
        if (errno != EEXIST) return -errno;
    }
    return -EBUSY;
}

static int cmd_fs_read(CmdFsFile *file, char *buf, int cap) {
    ssize_t n;
    do n = read(file->input, buf, cap); while (n < 0 && errno == EINTR);
    return n < 0 ? -errno : (int)n;
}

static int cmd_fs_write(CmdFsFile *file, char *buf, int size) {
    ssize_t n;
    do n = write(file->output, buf, size); while (n < 0 && errno == EINTR);
    return n < 0 ? -errno : (n ? (int)n : -EIO);
}

static int cmd_fs_ours(CmdFsPath *p, CmdFsFile *file) {
    struct stat s;
    return fstatat(p->dst, file->work, &s, AT_SYMLINK_NOFOLLOW) == 0 &&
        cmd_fs_id(&file->entry, &s);
}

static int cmd_fs_finish(CmdFsPath *p, CmdFsFile *file) {
    int fd = file->output;
    if (fchmod(fd, p->entry.st_mode & 0777) < 0) return -errno;
    file->output = -1;
    return close(fd) < 0 ? -errno : 0;
}

static int cmd_fs_publish(CmdFsPath *p, CmdFsFile *file) {
    if (!cmd_fs_ours(p, file)) return -ESTALE;
    if (renameat2(p->dst, file->work, p->dst, p->target, RENAME_NOREPLACE) < 0)
        return -errno;
    file->work[0] = 0;
    return 0;
}

static void cmd_fs_release(CmdFsPath *p, CmdFsFile *file) {
    if (file->input >= 0) close(file->input);
    if (file->output >= 0) close(file->output);
    if (file->work[0] && cmd_fs_ours(p, file)) unlinkat(p->dst, file->work, 0);
    free(file);
}
#endif
