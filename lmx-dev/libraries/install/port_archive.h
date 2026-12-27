#ifndef LMX_INSTALL_ARCHIVE_H
#define LMX_INSTALL_ARCHIVE_H
/* Decode only into a fresh private directory. No process, executable, owner,
   permission mask or special file from the archive is used to unpack it.
   The caller discards the entire stage on failure. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
#include "miniz.h"
#ifndef _WIN32
#include <unistd.h>
#endif

#define LI_REL 1024
#define LI_ABS 4096
#define LI_FILES 100000
#define LI_BUCKETS 32768
#define LI_LIMIT (4ULL * 1024 * 1024 * 1024)

typedef struct li_member {
    struct li_member *next;
    char *name, *target;
    uint64_t size;
    char type; /* 'f' file, 'd' directory, 'p' implicit parent, 's' symlink, 'h' hardlink */
} li_member;
typedef struct {
    li_member *table[LI_BUCKETS];
    const char *root;
    unsigned count, files;
    uint64_t bytes;
} li_tree;

static int li_part(const char *s, size_t n) {
    size_t i;
    char stem[8] = {0};
    if (!n || n > 255 || s[n-1] == '.' || s[n-1] == ' ') return 0;
    for (i = 0; i < n; ++i) {
        unsigned char c = (unsigned char)s[i];
        if (c < 32 || c == 127 || strchr("\\/:*?\"<>|", c)) return 0;
    }
    /* The same names must work on Windows, including with extensions. */
    for (i = 0; i < n && i < 7 && s[i] != '.' && s[i] != ' '; ++i)
        stem[i] = s[i] >= 'a' && s[i] <= 'z' ? (char)(s[i] - 32) : s[i];
    if (!strcmp(stem,"NUL") || !strcmp(stem,"PRN") ||
        !strcmp(stem,"AUX") || !strcmp(stem,"CON") ||
        !strcmp(stem,"CONIN$") || !strcmp(stem,"CONOUT$") || !strcmp(stem,"CLOCK$")) return 0;
    if ((!strncmp(stem,"COM",3) || !strncmp(stem,"LPT",3)) &&
        ((stem[3] >= '0' && stem[3] <= '9' && (n == 4 || s[4] == '.' || s[4] == ' ')) ||
         (n >= 5 && (unsigned char)s[3] == 0xc2 &&
          ((unsigned char)s[4] == 0xb9 || (unsigned char)s[4] == 0xb2 || (unsigned char)s[4] == 0xb3)))) return 0;
    return 1;
}

/* Resolve a relative link lexically. Never ask the filesystem to walk the
   supplied link text, which may itself name an earlier link. */
static int li_target(char *out, const char *name, const char *ref, char type) {
    const char *last = strrchr(name, '/');
    size_t n = type == 's' && last ? (size_t)(last - name) : 0;
    if (!*ref || *ref == '/' || n >= LI_REL) return 0;
    memcpy(out, name, n);
    while (*ref) {
        const char *slash = strchr(ref, '/');
        size_t len = slash ? (size_t)(slash - ref) : strlen(ref);
        if (len == 2 && !memcmp(ref,"..",2)) {
            if (!n) return 0;
            while (n && out[--n] != '/') {}
        } else if (!(len == 1 && *ref == '.')) {
            if (!li_part(ref,len) || n + len + 1 >= LI_REL) return 0;
            if (n) out[n++] = '/';
            memcpy(out+n,ref,len);
            n += len;
        }
        if (!slash) break;
        ref = slash + 1;
    }
    out[n] = 0;
    return n != 0;
}

static unsigned li_hash_name(const char *name) {
    unsigned v = 0;
    while (*name) v = (v * 31u) + (unsigned char)*name++;
    return v % LI_BUCKETS;
}
static li_member *li_lookup(li_tree *t, const char *name) {
    li_member *m = t->table[li_hash_name(name)];
    while (m && strcmp(name,m->name)) m = m->next;
    return m;
}

static int li_stage_path(char *out, li_tree *t, const char *name) {
    size_t n = strlen(t->root), len = strlen(name);
    if (n + len + 1 >= LI_ABS) return 0;
    memcpy(out,t->root,n);
    out[n] = '/';
    memcpy(out+n+1,name,len+1);
    return 1;
}

static int li_record(li_tree *t, const char *name, char type, uint64_t size, const char *link, char *full) {
    li_member *m = li_lookup(t, name);
    char dest[LI_REL] = {0};
    unsigned hash = li_hash_name(name);
    if (!li_stage_path(full,t,name)) return 0;
    if (m) {
        if (type == 'd' && m->type == 'p') m->type = 'd';
        else if (type != 'p' || (m->type != 'p' && m->type != 'd')) return 0;
        return li_folder(full);
    }
    if (++t->count > LI_FILES || size > LI_LIMIT - t->bytes) return 0;
    if (type == 's' || type == 'h') {
        if (!li_target(dest,name,link,type)) return 0;
    }
    if (type == 'p' || type == 'd') {
        if (!li_mkdir(full)) return 0;
    } else if (li_kind(full) != 0) return 0;
    m = (li_member *)calloc(1,sizeof(*m)+strlen(name)+strlen(dest)+2);
    if (!m) return 0;
    m->name = (char *)(m+1);
    strcpy(m->name,name);
    m->target = m->name + strlen(name) + 1;
    strcpy(m->target,dest);
    m->size = size;
    m->type = type;
    m->next = t->table[hash];
    t->table[hash] = m;
    t->bytes += size;
    if (type == 'f') ++t->files;
    return 1;
}

static int li_member_path(li_tree *t, char *name, char type, uint64_t size, const char *link, char *full) {
    char *p, *slash;
    unsigned depth = 0;
    size_t n;
    while (!strncmp(name,"./",2)) name += 2;
    n = strlen(name);
    if (type == 'd' && (!n || !strcmp(name,"."))) return 1;
    if (type == 'd' && name[n-1] == '/') name[--n] = 0;
    if (!n || n >= LI_REL || (type != 'f' && size)) return 0;
    for (p = name; (slash = strchr(p,'/')) != NULL; p = slash + 1) {
        if (++depth > 64 || !li_part(p,(size_t)(slash-p))) return 0;
        *slash = 0;
        if (!li_record(t,name,'p',0,NULL,full)) return 0;
        *slash = '/';
    }
    return li_part(p,strlen(p)) && li_record(t,name,type,size,link,full);
}

/* No archive member is opened for writing once a symlink exists. Resolve
   chains against the member table only. Dangling names and cycles fail. */
static int li_finish_links(li_tree *t) {
    unsigned i;
    for (i = 0; i < LI_BUCKETS; ++i) {
        li_member *m;
        for (m = t->table[i]; m; m = m->next) {
            char full[LI_ABS], src[LI_ABS];
            unsigned depth = 0;
            li_member *to = m;
            if (!*m->target) continue;
            while (to && *to->target && ++depth <= 64) to = li_lookup(t,to->target);
            if (!to || depth > 64 || !li_stage_path(full,t,m->name) || !li_stage_path(src,t,to->name)) return 0;
            if (to->type == 'f') {
                if (!li_regular(src)) return 0;
            } else if (m->type != 's' || !li_folder(src)) return 0;
#ifdef _WIN32
            /* Ordinary accounts need no privilege to duplicate a file. */
            {
                unsigned char buf[16384];
                size_t got;
                int ok;
                FILE *in, *out;
                if (to->type != 'f' || to->size > LI_LIMIT - t->bytes ||
                    li_kind(full) != 0) return 0;
                t->bytes += to->size;
                in = li_open(src,"rb");
                if (!in) return 0;
                out = li_open(full,"wb");
                ok = out != NULL;
                while (ok && (got = fread(buf,1,sizeof(buf),in)) != 0)
                    ok = fwrite(buf,1,got,out) == got;
                if (ferror(in)) ok = 0;
                fclose(in);
                if (out && fclose(out)) ok = 0;
                if (!ok) return 0;
            }
#else
            if (m->type == 'h') {
                if (link(src,full) != 0) return 0;
            } else {
                char rel[LI_ABS];
                size_t n = 0;
                const char *p;
                for (p = m->name; *p; ++p) {
                    if (*p != '/') continue;
                    if (n + 3 >= sizeof(rel)) return 0;
                    memcpy(rel+n,"../",3);
                    n += 3;
                }
                if (n + strlen(to->name) >= sizeof(rel)) return 0;
                strcpy(rel+n,to->name);
                if (symlink(rel,full) != 0) return 0;
            }
#endif
        }
    }
    return t->files != 0;
}

static int li_zip_one(li_tree *t, mz_zip_archive *z, mz_uint i) {
    mz_zip_archive_file_stat a;
    char name[LI_REL], full[LI_ABS], ref[LI_REL] = {0}, type;
    mz_uint n = mz_zip_reader_get_filename(z,i,NULL,0);
    unsigned mode;
    int ok;
    FILE *out;
    if (n < 2 || n > sizeof(name) || mz_zip_reader_get_filename(z,i,name,sizeof(name)) != n ||
        strlen(name)+1 != n || !mz_zip_reader_file_stat(z,i,&a) || a.m_is_encrypted || !a.m_is_supported) return 0;
    mode = a.m_external_attr >> 16;
    switch (mode & 0170000u) {
        case 0: type = a.m_is_directory ? 'd' : 'f'; break;
        case 0040000: type = 'd'; break;
        case 0100000: type = 'f'; break;
        case 0120000: type = 's'; break;
        default: return 0;
    }
    if (type != 'd' && a.m_is_directory) return 0;
    if (type == 's') {
        if (a.m_uncomp_size == 0 || a.m_uncomp_size >= sizeof(ref) ||
            !mz_zip_reader_extract_to_mem(z,i,ref,sizeof(ref)-1,0) || strlen(ref) != a.m_uncomp_size) return 0;
    }
    if (!li_member_path(t,name,type,type == 's' ? 0 : a.m_uncomp_size,ref,full)) return 0;
    if (type != 'f') return 1;
    out = li_open(full,"wb");
    if (!out) return 0;
    ok = mz_zip_reader_extract_to_cfile(z,i,out,0);
    if (fclose(out)) ok = 0;
    return ok && (!(mode & 0111) || li_executable(full));
}

static int li_zip(li_tree *t, FILE *f) {
    mz_zip_archive z;
    mz_uint i;
    int ok = 1;
    memset(&z,0,sizeof(z));
    if (!mz_zip_reader_init_cfile(&z,f,0,MZ_ZIP_FLAG_DO_NOT_SORT_CENTRAL_DIRECTORY)) return 0;
    if (z.m_total_files > LI_FILES) ok = 0;
    for (i = 0; ok && i < z.m_total_files; ++i) ok = li_zip_one(t,&z,i);
    return mz_zip_reader_end(&z) && ok;
}

/* A single gzip stream feeding 512-byte tar records. Neither the compressed
   archive nor an uncompressed toolchain has to fit in memory. */
typedef struct {
    unsigned char extra[65536];
    char name[LI_REL], link[LI_REL], full[LI_ABS];
    size_t extra_size, used;
    uint64_t left;
    FILE *file;
    unsigned zeros, headers;
    int executable;
    char meta;
} li_tar;

static int li_tar_text(char *dst, const unsigned char *src, size_t n) {
    size_t len = 0;
    while (len < n && src[len]) ++len;
    if (len >= LI_REL) return 0;
    memcpy(dst,src,len);
    dst[len] = 0;
    return 1;
}

static int li_tar_extra(li_tar *a) {
    size_t n = a->extra_size, i = 0;
    unsigned char *s = a->extra;
    if (a->meta == 'K' || a->meta == 'L') {
        char *dst = a->meta == 'L' ? a->name : a->link;
        if (n && !s[n-1]) --n;
        return n && !*dst && !memchr(s,0,n) && li_tar_text(dst,s,n);
    }
    /* POSIX extended records. Size overrides and sparse files are not a
       format used by our tools; do not reinterpret them as plain payloads. */
    while (i < n) {
        size_t length = 0, start = i, end;
        char *dst = NULL;
        while (i < n && s[i] >= '0' && s[i] <= '9') {
            length = length * 10 + (s[i++] - '0');
            if (length > n - start) return 0;
        }
        end = start + length;
        if (i + 1 >= end || s[i++] != ' ' || s[end-1] != '\n' || memchr(s+i,0,end-1-i)) return 0;
        if (end-i >= 6 && !memcmp(s+i,"path=",5)) {
            dst = a->name; i += 5;
        } else if (end-i >= 10 && !memcmp(s+i,"linkpath=",9)) {
            dst = a->link; i += 9;
        } else if ((end-i >= 6 && !memcmp(s+i,"size=",5)) ||
                   (end-i >= 11 && !memcmp(s+i,"GNU.sparse",10))) return 0;
        if (dst && (a->meta == 'g' || *dst || i >= end-1 || !li_tar_text(dst,s+i,end-1-i))) return 0;
        i = end;
    }
    return 1;
}

static int li_octal(const unsigned char *p, size_t n, uint64_t *value) {
    size_t i = 0;
    uint64_t v = 0;
    while (i < n && p[i] == ' ') ++i;
    if (i == n || p[i] < '0' || p[i] > '7') return 0;
    while (i < n && p[i] >= '0' && p[i] <= '7') v = v*8 + (p[i++]-'0');
    while (i < n && (!p[i] || p[i] == ' ')) ++i;
    *value = v;
    return i == n;
}

static int li_tar_header(li_tree *t, li_tar *a, const unsigned char *b) {
    uint64_t size, mode, checksum;
    unsigned i, sum = 0;
    char type;
    for (i = 0; i < 512; ++i) sum += b[i];
    if (sum == 0) {
        if (*a->name || *a->link) return 0;
        ++a->zeros;
        return 1;
    }
    if (a->zeros || ++a->headers > LI_FILES * 3) return 0;
    for (i = 148; i < 156; ++i) sum = sum - b[i] + ' ';
    if (!li_octal(b+148,8,&checksum) || checksum != sum ||
        !li_octal(b+124,12,&size) || !li_octal(b+100,8,&mode)) return 0;
    switch (b[156]) {
        case 0: case '0': type = 'f'; break;
        case '5': type = 'd'; break;
        case '1': type = 'h'; break;
        case '2': type = 's'; break;
        case 'K': case 'L': case 'x': case 'g':
            if (!size || size > sizeof(a->extra)) return 0;
            a->meta = (char)b[156];
            a->extra_size = (size_t)size;
            a->used = 0;
            a->left = size;
            return 1;
        default: return 0;
    }
    if (!*a->name) {
        size_t n = 0;
        if (!memcmp(b+257,"ustar\0",6) && b[345]) {
            if (!li_tar_text(a->name,b+345,155)) return 0;
            n = strlen(a->name);
            a->name[n++] = '/';
        }
        if (!li_tar_text(a->name+n,b,100)) return 0;
    }
    if ((type == 's' || type == 'h') && !*a->link && !li_tar_text(a->link,b+157,100)) return 0;
    if (!li_member_path(t,a->name,type,size,a->link,a->full)) return 0;
    *a->name = *a->link = 0;
    if (type == 'f') {
        a->left = size;
        a->executable = (mode & 0111) != 0;
        a->file = li_open(a->full,"wb");
        if (!a->file) return 0;
    }
    return 1;
}

static int li_tar_record(li_tree *t, li_tar *a, const unsigned char *b) {
    if (a->left) {
        size_t n = a->left < 512 ? (size_t)a->left : 512;
        if (a->meta) {
            memcpy(a->extra+a->used,b,n);
            a->used += n;
        } else if (!a->file || fwrite(b,1,n,a->file) != n) return 0;
        a->left -= n;
    } else if (!li_tar_header(t,a,b)) return 0;
    if (!a->left && a->meta) {
        if (!li_tar_extra(a)) return 0;
        a->meta = 0;
    }
    if (!a->left && a->file) {
        int fail = fclose(a->file);
        a->file = NULL;
        if (fail || (a->executable && !li_executable(a->full))) return 0;
    }
    return 1;
}

static int li_gzip_header(FILE *f) {
    unsigned char buf[10];
    unsigned flags, i;
    if (fread(buf,1,10,f) != 10 || buf[0] != 31 || buf[1] != 139 || buf[2] != 8) return 0;
    flags = buf[3];
    if (flags & 0xe2) return 0; /* reserved or optional header CRC */
    if (flags & 4) {
        if (fread(buf,1,2,f) != 2 || fseek(f,buf[0]+256L*buf[1],SEEK_CUR)) return 0;
    }
    for (i = 8; i <= 16; i *= 2) {
        unsigned n = 0;
        if (flags & i) {
            int ch;
            while ((ch = fgetc(f)) != 0) if (ch == EOF || ++n > 65535) return 0;
        }
    }
    return 1;
}

static int li_gzip_tar(li_tree *t, FILE *f) {
    tinfl_decompressor stream;
    unsigned char in[32768], out[TINFL_LZ_DICT_SIZE], footer[8];
    size_t offset = 0, avail = 0, pos = 0, delivered = 0;
    uint64_t total = 0;
    mz_ulong crc = MZ_CRC32_INIT;
    li_tar a;
    memset(&a,0,sizeof(a));
    if (!li_gzip_header(f)) return 0;
    tinfl_init(&stream);
    for (;;) {
        size_t got, used;
        tinfl_status status;
        if (!avail) {
            avail = fread(in,1,sizeof(in),f);
            if (!avail) goto fail;
            pos = 0;
        }
        used = avail;
        got = sizeof(out)-offset;
        status = tinfl_decompress(&stream,in+pos,&used,out,out+offset,&got,TINFL_FLAG_HAS_MORE_INPUT);
        if (status < 0 || (!used && !got && status != TINFL_STATUS_DONE)) goto fail;
        avail -= used;
        pos += used;
        total += got;
        if (total > LI_LIMIT + 512ULL*1024*1024) goto fail;
        crc = mz_crc32(crc,out+offset,got);
        offset += got;
        while (delivered + 512 <= offset) {
            if (!li_tar_record(t,&a,out+delivered)) goto fail;
            delivered += 512;
        }
        if (offset == sizeof(out)) offset = delivered = 0;
        if (status == TINFL_STATUS_DONE) break;
    }
    if (a.zeros < 2 || a.left || a.file || offset != delivered ||
        fseek(f,-(long)avail,SEEK_CUR) || fread(footer,1,8,f) != 8 ||
        MZ_READ_LE32(footer) != (mz_uint32)crc ||
        MZ_READ_LE32(footer+4) != (mz_uint32)total || fgetc(f) != EOF || ferror(f)) goto fail;
    return 1;
fail:
    if (a.file) fclose(a.file);
    return 0;
}

static int li_unpack(const char *format, const char *verified_archive, const char *empty_stage_directory) {
    li_tree *t;
    FILE *f;
    int ok;
    unsigned i;
    if (!li_folder(empty_stage_directory) || !li_regular(verified_archive)) return 0;
    f = li_open(verified_archive,"rb");
    if (!f) return 0;
    t = (li_tree *)calloc(1,sizeof(*t));
    if (!t) { fclose(f); return 0; }
    t->root = empty_stage_directory;
    if (!strcmp(format,"zip")) ok = li_zip(t,f);
    else if (!strcmp(format,"tar.gz")) ok = li_gzip_tar(t,f);
    else ok = 0;
    if (fclose(f)) ok = 0;
    if (ok) ok = li_finish_links(t);
    for (i = 0; i < LI_BUCKETS; ++i) {
        li_member *m = t->table[i];
        while (m) {
            li_member *next = m->next;
            free(m);
            m = next;
        }
    }
    free(t);
    return ok;
}
#endif
