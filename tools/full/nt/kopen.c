/* Win32 file descriptor adapter for klib. The knet API owns sockets.
   Keep fopen-like lifetime rules separate from the reader's descriptor:
   as with upstream kopen(), the caller closes the descriptor itself. */
#include "knetfile.h"
#include <ctype.h>
#include <errno.h>
#include <io.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

struct win_source { FILE *file; int pipe; };
void *kopen(const char *name, int *fd) {
    if (!fd || !name) { errno=EINVAL; return NULL; }
    *fd=-1;
    struct win_source *s=calloc(1, sizeof(*s));
    if (!s) return NULL;
    const char *p=name;
    while (*p && isspace((unsigned char)*p)) p++;
    if (!strcmp(name,"-")) *fd=0;
    else if (*p=='<') {
        s->pipe=1;
        s->file=_popen(p+1,"rb");
        if (s->file) *fd=_dup(_fileno(s->file));
    } else if (!strncmp(name,"http://",7) || !strncmp(name,"ftp://",6)) {
        /* SOCKET is not a CRT descriptor on Windows. Spool to a private
           temporary stream so read(), close() and fdopen() retain their ABI. */
        if (!knet_win32_init()) {
            knetFile *remote=knet_open(name,"r");
            if (remote) {
                unsigned char buf[8192];
                int n;
                s->file=tmpfile();
                if (s->file) {
                    while ((n=knet_read(remote,buf,sizeof(buf)))>0)
                        if (fwrite(buf,1,n,s->file)!=(size_t)n) break;
                    if (n==0 && fseek(s->file,0,SEEK_SET)==0)
                        *fd=_dup(_fileno(s->file));
                }
                knet_close(remote);
            }
            knet_win32_destroy();
        }
    } else *fd=_open(name,_O_RDONLY | _O_BINARY);
    if (*fd>=0) return s;
    if (s->file) { if (s->pipe) _pclose(s->file); else fclose(s->file); }
    free(s);
    return NULL;
}
int kclose(void *opaque) {
    struct win_source *s=opaque;
    if (!s) {errno=EINVAL; return -1;}
    int rc=0;
    if (s->file) rc=s->pipe?_pclose(s->file):fclose(s->file);
    free(s);
    return rc;
}
