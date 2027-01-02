#ifndef LMX_WASI_COMMANDER_FS_H
#define LMX_WASI_COMMANDER_FS_H
#ifndef __wasi__
#error "The Commander WASI filesystem port requires wasi-libc."
#endif
/* Force-include before the generated Commander unit. WASI preview 1 has
   path_link, path_unlink_file and exclusive creation but no renameat2. */
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#include <wasi/api.h>
#include <wasi/libc-find-relpath.h>

static inline int nc_wasi_leaf(const char *s) {
    return *s && strcmp(s, ".") && strcmp(s, "..") && !strpbrk(s, "/\\:");
}

static inline int nc_wasi_same_file(int dir, const char *leaf, const struct stat *expected) {
    struct stat actual;
    if (fstatat(dir, leaf, &actual, AT_SYMLINK_NOFOLLOW)) return -1;
    if (!S_ISREG(actual.st_mode) || actual.st_dev != expected->st_dev ||
        actual.st_ino != expected->st_ino || actual.st_nlink < 2) {
        errno = ESTALE;
        return -1;
    }
    return 0;
}

/* Select the existing nc_rename_exclusive port in ports/rename_exclusive.h.
   Only publication of the new name is atomic. A process killed after that
   point can leave both names. Never "undo" a failed unlink by deleting the
   destination, which by then may belong to someone else. As WASI lacks
   unlink-if-unchanged, the caller must own the source directory throughout
   the final identity check and unlink. This cannot move directories. */
#define RENAME_NOREPLACE 1U
static inline int renameat2(int src, const char *from, int dst, const char *to, unsigned flags) {
    if (flags != RENAME_NOREPLACE || src < 0 || dst < 0 ||
        !nc_wasi_leaf(from) || !nc_wasi_leaf(to)) {
        errno = EINVAL;
        return -1;
    }
    struct stat original;
    if (fstatat(src, from, &original, AT_SYMLINK_NOFOLLOW)) return -1;
    if (!S_ISREG(original.st_mode) || !original.st_ino) {
        errno = ENOTSUP;
        return -1;
    }
    /* linkat itself fails with EEXIST for every occupied destination. */
    if (linkat(src, from, dst, to, 0)) return -1;
    if (nc_wasi_same_file(dst, to, &original) || nc_wasi_same_file(src, from, &original))
        return -1;
    return unlinkat(src, from, 0);
}

/* Resolve a temporary file's parent relative to the matching preopen.
   Traverse one directory at a time, refusing symlinks and parent components.
   Return an owned descriptor even if the parent is the preopen itself. */
static inline int nc_wasi_temp_parent(const char *path) {
    char scratch[PATH_MAX], *relative = scratch;
    const char *prefix;
    int root = __wasilibc_find_relpath(path, &prefix, &relative, sizeof scratch);
    if (root < 0) return -1;
    const int flags = O_DIRECTORY | O_RDONLY | O_NOFOLLOW | O_CLOEXEC;
    int dir = openat(root, ".", flags);
    if (dir < 0) return -1;
    const char *at = relative, *slash;
    while ((slash = strchr(at, '/'))) {
        size_t n = (size_t)(slash-at);
        if (n && !(n == 1 && *at == '.')) {
            char part[NAME_MAX+1];
            if (n > NAME_MAX) { close(dir); errno = ENAMETOOLONG; return -1; }
            memcpy(part, at, n);
            part[n] = 0;
            if (!nc_wasi_leaf(part)) { close(dir); errno = EINVAL; return -1; }
            /* Node's WASI hosts need not enforce O_NOFOLLOW in path_open.
               Check the entry itself and pin that same directory by fd. */
            struct stat entry, opened;
            if (fstatat(dir, part, &entry, AT_SYMLINK_NOFOLLOW)) {
                int error = errno;
                close(dir);
                errno = error;
                return -1;
            }
            if (!S_ISDIR(entry.st_mode) || !entry.st_ino) {
                close(dir);
                errno = ENOTDIR;
                return -1;
            }
            int next = openat(dir, part, flags);
            int error = errno;
            close(dir);
            if (next < 0) { errno = error; return -1; }
            if (fstat(next, &opened) || !S_ISDIR(opened.st_mode) ||
                opened.st_dev != entry.st_dev || opened.st_ino != entry.st_ino) {
                close(next);
                errno = ESTALE;
                return -1;
            }
            dir = next;
        }
        at = slash+1;
    }
    const char *last = strrchr(path, '/');
    if (!nc_wasi_leaf(at) || strcmp(at, last ? last+1 : path)) {
        close(dir);
        errno = EINVAL;
        return -1;
    }
    return dir;
}

/* The host supplies private creation permissions (WASI has no mode field).
   Use a private preopen or set a 0077 process umask before starting Node. */
static inline int nc_wasi_temp(char *path, int directory) {
    static const char alphabet[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
    size_t length = strlen(path);
    if (length < 6 || strcmp(path+length-6, "XXXXXX")) {
        errno = EINVAL;
        return -1;
    }
    int dir = nc_wasi_temp_parent(path);
    if (dir < 0) return -1;
    char *suffix = path+length-6;
    const char *leaf = strrchr(path, '/');
    leaf = leaf ? leaf+1 : path;
    int result = -1, error = EEXIST;
    for (unsigned attempt = 0; attempt < 128; ++attempt) {
        /* The IDE debugger accepts only six alphanumeric suffix bytes.
           Reject the high eight values to keep every letter equiprobable. */
        unsigned char bytes[12];
        error = __wasi_random_get(bytes, sizeof bytes);
        if (error) break;
        unsigned used = 0;
        for (unsigned i = 0; i < sizeof bytes && used < 6; ++i)
            if (bytes[i] < 248) suffix[used++] = alphabet[bytes[i] % 62];
        if (used != 6) { error = EIO; continue; }
        result = directory ? mkdirat(dir, leaf, 0700) :
            openat(dir, leaf, O_RDWR | O_CREAT | O_EXCL | O_NOFOLLOW | O_CLOEXEC, 0600);
        if (result >= 0) break;
        error = errno;
        if (error != EEXIST) break;
    }
    close(dir);
    if (result < 0) {
        memcpy(suffix, "XXXXXX", 6);
        errno = error;
    }
    return result;
}

static inline int mkstemp(char *path) { return nc_wasi_temp(path, 0); }
static inline char *mkdtemp(char *path) { return nc_wasi_temp(path, 1) < 0 ? NULL : path; }

#endif
