/* Linux port for text data. The input descriptor stays open while editing.
 * Only the L2 editor owns the piece table, line index and save state. */
#ifndef LMX_COMMANDER_PORT_TEXT_H
#define LMX_COMMANDER_PORT_TEXT_H
#include "port_operations.h"

typedef struct CmdTxSource {
    CmdFsPath *home, *alternate;
    CmdFsFile *pending;
    int input;
} CmdTxSource;

static int cmd_tx_open(CmdTxSource *f, const char *name) {
    int rc;
    CmdFsFile file;
    f->input = -1;
    f->home = cmd_fs_new();
    if (!f->home) return -ENOMEM;
    rc = cmd_fs_path(f->home, 0, name);
    if (rc < 0) return rc;
    rc = cmd_fs_stat(f->home);
    if (rc < 0) return rc;
    if (rc != 1) return -ENOTSUP;
    file.input = -1;
    rc = cmd_fs_input(f->home, &file);
    f->input = file.input;
    if (rc < 0) return rc;
    f->home->dst = fcntl(f->home->src, F_DUPFD_CLOEXEC, 0);
    if (f->home->dst < 0) return -errno;
    strcpy(f->home->target, f->home->source);
    return 0;
}

static long long cmd_tx_size(CmdTxSource *f) { return f->home->entry.st_size; }

static int cmd_tx_read(CmdTxSource *f, char *buf, long long off, int length) {
    ssize_t n;
    do n = pread(f->input, buf, length, (off_t)off); while (n < 0 && errno == EINTR);
    return n < 0 ? -errno : n ? (int)n : -ESTALE;
}

static void cmd_tx_abandon(CmdTxSource *f) {
    if (f->pending) cmd_fs_release(f->alternate ? f->alternate : f->home, f->pending);
    f->pending = NULL;
}

static void cmd_tx_close(CmdTxSource *f) {
    if (!f) return;
    cmd_tx_abandon(f);
    if (f->input >= 0) close(f->input);
    if (f->home) cmd_fs_close(f->home);
    if (f->alternate) cmd_fs_close(f->alternate);
    free(f);
}

/* Capture a new output name. The next save stage creates the temporary file. */
static int cmd_tx_choose(CmdTxSource *f, const char *name) {
    CmdFsPath *p;
    int rc;
    if (f->alternate) f->alternate = cmd_fs_close(f->alternate);
    if (!name) return 0;
    p = cmd_fs_new();
    if (!p) return -ENOMEM;
    rc = cmd_fs_path(p, 1, name);
    if (rc < 0) { cmd_fs_close(p); return rc; }
    p->src = fcntl(p->dst, F_DUPFD_CLOEXEC, 0);
    if (p->src < 0) { int e = errno; cmd_fs_close(p); return -e; }
    strcpy(p->source, p->target);
    f->alternate = p;
    return 0;
}

static int cmd_tx_verify(CmdTxSource *f) {
    struct stat now, *old = &f->home->entry;
    if (!f->alternate) return cmd_fs_same(f->home, 1);
    /* An editor may have replaced the name. Save As can still read the
     * original open inode unless its contents have also changed in place. */
    if (fstat(f->input, &now) < 0) return -errno;
    if (!cmd_fs_id(old, &now) || now.st_size != old->st_size ||
        now.st_mtim.tv_sec != old->st_mtim.tv_sec ||
        now.st_mtim.tv_nsec != old->st_mtim.tv_nsec) return -ESTALE;
    return cmd_fs_vacant(f->alternate);
}

static int cmd_tx_stage(CmdTxSource *f) {
    f->pending = calloc(1, sizeof(*f->pending));
    if (!f->pending) return -ENOMEM;
    f->pending->input = f->pending->output = -1;
    return cmd_fs_temp(f->alternate ? f->alternate : f->home, f->pending);
}

static int cmd_tx_write(CmdTxSource *f, char *buf, int len) {
    return cmd_fs_write(f->pending, buf, len);
}

static int cmd_tx_install(CmdTxSource *f) {
    CmdFsPath *p = f->alternate ? f->alternate : f->home;
    CmdFsFile *out = f->pending;
    int rc, fd;
    struct stat written;
    if (!cmd_fs_ours(p, out)) return -ESTALE;
    if (fsync(out->output) != 0) return -errno;
    fd = openat(p->dst, out->work, O_RDONLY | O_CLOEXEC | O_NOFOLLOW);
    if (fd < 0) return -errno;
    out->input = fd;
    if (fstat(fd, &written) != 0) return -errno;
    if (!cmd_fs_id(&out->entry, &written)) return -ESTALE;
    rc = cmd_fs_finish(f->home, out);
    if (rc < 0) return rc;
    rc = cmd_tx_verify(f);
    if (rc < 0) return rc;
    if (!cmd_fs_ours(p, out)) return -ESTALE;
    if (renameat2(p->dst, out->work, p->dst, p->target,
                  f->alternate ? RENAME_NOREPLACE : 0) != 0) return -errno;
    out->work[0] = 0;
    out->input = -1;
    cmd_tx_abandon(f);
    if (f->alternate) {
        cmd_fs_close(f->home);
        f->home = p;
        f->alternate = NULL;
    }
    close(f->input);
    f->input = fd;
    p->entry = written;
    /* rename changes ctime. Use the descriptor to record the new version. */
    if (fstat(fd, &written) == 0) p->entry = written;
    return 0;
}
#endif
