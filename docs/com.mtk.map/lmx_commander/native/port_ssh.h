#ifndef NC_PORT_SSH_H
#define NC_PORT_SSH_H

#include <curl_abi.h>
#include <curl/curl.h>
#include <libssh2.h>
#include <sqlite3.h>
#include <vterm.h>
#include <time.h>
#include <errno.h>
#include <sys/stat.h>
#ifdef _WIN32
#include <windows.h>
#endif

/* Lifetime of all buffers passed to nonblocking library calls is the job's,
   never the event's. Database rows contain only public connection settings. */
typedef struct NcProfile {
    char name[545], address[513], key[1025];
} NcProfile;
typedef struct NcSsh {
    NcProfile options, *profile;
    char user[513], host[513], endpoint[544], fingerprint[96], known[96], type[80];
    char pub[1030], secret[1025], mask[1025], status[160];
    CURL *easy;
    CURLM *multi;
    curl_socket_t socket;
    LIBSSH2_SESSION *session;
    LIBSSH2_CHANNEL *channel;
    int port, stage, panel, writing, rows, cols, resizing, offset, first, count;
    time_t deadline;
    char *lines[1024];
    char revision[48], shared[4096], offer[4096], editing[4096];
    int generation, proposed;
} NcSsh;

/* "SSH #", signed decimal int, three pairs of spaces, three strings, NUL.
   The shorter online form substitutes host for address. */
#define NC_SSH_LABEL_BYTES (5U + 11U + 6U + sizeof(((NcSsh *)0)->status) \
    + sizeof(((NcProfile *)0)->name) - 1U + sizeof(((NcProfile *)0)->address) - 1U)

static int nc_ssh_phase(NcSsh *s) { return s?s->stage:0; }
static int nc_ssh_waiting(NcSsh *s) { return s && s->stage!=9; }
static void nc_ssh_zero(void *p, size_t n) {
    volatile unsigned char *v=p;
    while (n--) *v++=0;
}
static void nc_ssh_clear(NcSsh *s) {
    nc_ssh_zero(s->secret,sizeof s->secret);
    memset(s->mask,0,sizeof s->mask);
}
static int nc_ssh_edit(char *s,size_t cap,int k,const char *text) {
    size_t n=strlen(s);
    if (n>=cap) return 0;
    if (k==8 && n) {
        do --n; while (n && ((unsigned char)s[n]&192)==128);
        nc_ssh_zero(s+n,cap-n);
    } else if (k==2000 && text && n+strlen(text)<cap && !strpbrk(text,"\r\n\t")) {
        strcpy(s+n,text);
    } else return 0;
    return 1;
}
static void nc_ssh_secret(NcSsh *s,int k,const char *text) {
    if (nc_ssh_edit(s->secret,sizeof s->secret,k,text)) {
        int n=0;
        for (unsigned char *p=(unsigned char *)s->secret;*p;p++)
            if ((*p&192)!=128) s->mask[n++]='*';
        s->mask[n]=0;
    }
}

/* One SQLite statement per change. Never overwrite an existing pin,
   including when another window saves a different one during confirmation. */
static int nc_ssh_store_op(int op,int row,NcProfile *p,NcSsh *s,int approved) {
    static const char *sql[]={
        "SELECT count(*) FROM profile",
        "SELECT name,address,keypath FROM profile ORDER BY name LIMIT 1 OFFSET ?1",
        "INSERT OR REPLACE INTO profile VALUES(?1,?2,?3)",
        "DELETE FROM profile WHERE name=?1 AND address=?2 AND keypath=?3",
        "SELECT count(*) FROM trusted",
        "SELECT endpoint,hash,'' FROM trusted ORDER BY endpoint LIMIT 1 OFFSET ?1",
        "INSERT INTO trusted VALUES(?1,?2) ON CONFLICT(endpoint) DO NOTHING",
        "DELETE FROM trusted WHERE endpoint=?1 AND hash=?2",
        "SELECT hash FROM trusted WHERE endpoint=?1"
    };
    int create=op==2 || op==6;
    int change=create || op==3 || op==7;
    if (op<0 || op>8 || change!=approved) return -1;
#ifdef _WIN32
    WCHAR full[4096];
    char path[4096];
    DWORD n=GetEnvironmentVariableW(L"USERPROFILE",full,4096);
    if (!n || n+sizeof(L"\\.lmx-ssh.sqlite3")/sizeof(WCHAR)>4096 || full[1]!=':') return -1;
    wcscpy(full+n,L"\\.lmx-ssh.sqlite3");
    if (!change && GetFileAttributesW(full)==INVALID_FILE_ATTRIBUTES && GetLastError()==ERROR_FILE_NOT_FOUND) return 0;
    if (!WideCharToMultiByte(CP_UTF8,0,full,-1,path,sizeof path,NULL,NULL)) return -1;
#else
    const char *home=getenv("HOME");
    char path[4096];
    if (!home || home[0]!='/') return -1;
    int n=snprintf(path,sizeof path,"%s/.lmx-ssh.sqlite3",home);
    if (n<1 || n>=(int)sizeof path) return -1;
    struct stat info;
    if (!change && lstat(path,&info)<0 && errno==ENOENT) return 0;
#endif
    sqlite3 *db=NULL;
    sqlite3_stmt *q=NULL;
    int result=-1;
    int flags=change?SQLITE_OPEN_READWRITE:SQLITE_OPEN_READONLY;
    if (create) flags|=SQLITE_OPEN_CREATE;
    if (sqlite3_open_v2(path,&db,flags|SQLITE_OPEN_NOFOLLOW,NULL)!=SQLITE_OK) goto done;
    if (sqlite3_exec(db,"PRAGMA trusted_schema=OFF",NULL,NULL,NULL)!=SQLITE_OK) goto done;
    if (create && sqlite3_exec(db,
        "CREATE TABLE IF NOT EXISTS profile(name TEXT PRIMARY KEY,address TEXT NOT NULL,keypath TEXT NOT NULL);"
        "CREATE TABLE IF NOT EXISTS trusted(endpoint TEXT PRIMARY KEY,hash TEXT NOT NULL);",NULL,NULL,NULL)!=SQLITE_OK) goto done;
    if (sqlite3_prepare_v2(db,sql[op],-1,&q,NULL)!=SQLITE_OK) goto done;
    if (op==1 || op==5) sqlite3_bind_int(q,1,row);
    if (op==2 || op==3 || op==7) {
        sqlite3_bind_text(q,1,p->name,-1,SQLITE_STATIC);
        sqlite3_bind_text(q,2,p->address,-1,SQLITE_STATIC);
        if (op!=7) sqlite3_bind_text(q,3,p->key,-1,SQLITE_STATIC);
    }
    if (op==6 || op==8) {
        sqlite3_bind_text(q,1,s->endpoint,-1,SQLITE_STATIC);
        if (op==6) sqlite3_bind_text(q,2,s->fingerprint,-1,SQLITE_STATIC);
    }
    int rc=sqlite3_step(q);
    if (rc==SQLITE_DONE) result=0;
    if (rc==SQLITE_ROW) {
        if (op==0 || op==4) result=sqlite3_column_int(q,0);
        if (op==1 || op==5) {
            const char *a=(const char *)sqlite3_column_text(q,0);
            const char *b=(const char *)sqlite3_column_text(q,1);
            const char *c=(const char *)sqlite3_column_text(q,2);
            if (!a || !b || !c || (op==1 && strlen(a)>128) || strlen(a)>=sizeof p->name || strlen(b)>=sizeof p->address || strlen(c)>=sizeof p->key) goto done;
            strcpy(p->name,a); strcpy(p->address,b); strcpy(p->key,c);
            result=1;
        }
        if (op==8) {
            const char *hash=(const char *)sqlite3_column_text(q,0);
            if (!hash || strlen(hash)>=sizeof s->known) goto done;
            strcpy(s->known,hash);
            result=strcmp(hash,s->fingerprint)==0?1:2;
        }
    }
done:
    sqlite3_finalize(q);
    sqlite3_close(db);
    return result;
}

/* Reads never create files or tables. A write is dispatched only from
 * a successful root confirmation for that individual profile or host. */
static int nc_ssh_store(int op,int row,NcProfile *p,NcSsh *s) {
    return nc_ssh_store_op(op,row,p,s,0);
}
static int nc_ssh_store_root(int op,NcProfile *p,NcSsh *s) {
    return nc_ssh_store_op(op,0,p,s,1);
}

/* libvterm supplies cells before a normal screen scroll. Keep UTF-8 text
   only in history. Live cells retain the original palette and attributes. */
static int nc_ssh_scroll(int cols,const VTermScreenCell *cells,void *data) {
    NcSsh *s=data;
    char *line=malloc(1+(size_t)cols*4*VTERM_MAX_CHARS_PER_CELL);
    if (!line) return 0;
    unsigned char *p=(unsigned char *)line;
    for (int i=0;i<cols;i++) {
        if (cells[i].chars[0]==UINT32_MAX) continue;
        if (cells[i].attrs.conceal || !cells[i].chars[0]) { *p++=' '; continue; }
        for (int j=0;j<VTERM_MAX_CHARS_PER_CELL && cells[i].chars[j];j++) {
            unsigned v=cells[i].chars[j];
            if (v<32 || v>0x10ffff || (v>=0xd800 && v<0xe000)) v=' ';
            if (v<128) { *p++=v; continue; }
            if (v>=65536) { *p++=240|(v>>18); *p++=128|((v>>12)&63); }
            else if (v>=2048) *p++=224|(v>>12);
            if (v>=2048) *p++=128|((v>>6)&63);
            else *p++=192|(v>>6);
            *p++=128|(v&63);
        }
    }
    while (p>(unsigned char *)line && p[-1]==' ') p--;
    *p=0;
    int pos=(s->first+s->count)%1024;
    free(s->lines[pos]); s->lines[pos]=line;
    if (s->count<1024) s->count++;
    else s->first=(s->first+1)%1024;
    if (s->offset && s->offset<s->count) s->offset++;
    return 1;
}
static char *nc_ssh_history(NcSsh *s,int row) {
    int index=s->count-s->offset+row;
    return index>=0 && index<s->count?s->lines[(s->first+index)%1024]:"";
}
static NcSsh *nc_ssh_new(const char *address,VTerm *vt) {
    static const VTermScreenCallbacks cb={.sb_pushline=nc_ssh_scroll};
    const char *at=strchr(address,'@');
    if (!at || at==address || strlen(address)>512 || (at[1]=='[' && !strchr(at+1,']'))) return NULL;
    NcSsh *s=calloc(1,sizeof *s);
    if (!s) return NULL;
    s->profile=&s->options;
    strcpy(s->profile->address,address);
    memcpy(s->user,address,at-address);
    strcpy(s->host,at+1);
    char *colon=strchr(s->host[0]=='['?strchr(s->host,']'):s->host,':');
    s->port=22;
    if (colon) { *colon++=0; s->port=atoi(colon); }
    for (char *p=s->host;*p;p++) if (*p>='A' && *p<='Z') *p+='a'-'A';
    snprintf(s->endpoint,sizeof s->endpoint,"%s:%d",s->host,s->port);
    vterm_screen_set_callbacks(vterm_obtain_screen(vt),&cb,s);
    return s;
}

/* CONNECT_ONLY opens TCP with curl's threaded resolver and address selection.
   Keep the easy handle in the multi until libssh2 is done with its socket. */
static int nc_ssh_tcp(NcSsh *s) {
    static int initialized;
    if (!initialized) {
        if (curl_global_init(CURL_GLOBAL_DEFAULT)!=CURLE_OK || libssh2_init(0)) return -1;
        initialized=1;
    }
    if (!s->easy) {
        char url[576];
        snprintf(url,sizeof url,"http://%s/",s->endpoint);
        s->multi=curl_multi_init(); s->easy=curl_easy_init();
        if (!s->multi || !s->easy ||
            curl_easy_setopt(s->easy,CURLOPT_CONNECT_ONLY,1L) ||
            curl_easy_setopt(s->easy,CURLOPT_PROXY,"") ||
            curl_easy_setopt(s->easy,CURLOPT_NOSIGNAL,1L) ||
            curl_easy_setopt(s->easy,CURLOPT_CONNECTTIMEOUT_MS,15000L) ||
            curl_easy_setopt(s->easy,CURLOPT_URL,url) ||
            curl_multi_add_handle(s->multi,s->easy)) return -1;
    }
    int running;
    if (curl_multi_perform(s->multi,&running)) return -1;
    if (running) return 0;
    CURLMsg *msg=curl_multi_info_read(s->multi,&running);
    if (!msg || msg->msg!=CURLMSG_DONE || msg->data.result ||
        curl_easy_getinfo(s->easy,CURLINFO_ACTIVESOCKET,&s->socket) || s->socket==CURL_SOCKET_BAD) return -1;
    s->session=libssh2_session_init();
    if (!s->session) return -1;
    libssh2_session_set_blocking(s->session,0);
    return 1;
}

#include <mbedtls/base64.h>
static int nc_ssh_identify(NcSsh *s) {
    size_t len,n;
    int kind;
    const unsigned char *key=(const unsigned char *)libssh2_session_hostkey(s->session,&len,&kind);
    const unsigned char *hash=(const unsigned char *)libssh2_hostkey_hash(s->session,LIBSSH2_HOSTKEY_HASH_SHA256);
    if (!hash || !key || len<5 || key[0] || key[1] || key[2] || !key[3] || key[3]>=sizeof s->type || 4U+key[3]>len) return -1;
    for (int i=0;i<key[3];i++) if (key[i+4]<33 || key[i+4]>126) return -1;
    memcpy(s->type,key+4,key[3]);
    strcpy(s->fingerprint,"SHA256:");
    if (mbedtls_base64_encode((unsigned char *)s->fingerprint+7,sizeof s->fingerprint-7,&n,hash,32)) return -1;
    if (n && s->fingerprint[n+6]=='=') s->fingerprint[n+6]=0;
    return nc_ssh_store(8,0,NULL,s);
}
static int nc_ssh_auth(NcSsh *s) {
    if (s->profile->key[0]) {
        snprintf(s->pub,sizeof s->pub,"%s.pub",s->profile->key);
        FILE *f=fopen(s->pub,"rb");
        int paired=f!=NULL;
        if (f) fclose(f);
        return libssh2_userauth_publickey_fromfile(s->session,s->user,paired?s->pub:NULL,s->profile->key,s->secret[0]?s->secret:NULL);
    }
    return libssh2_userauth_password(s->session,s->user,s->secret);
}
/* The socket belongs solely to curl. Make libssh2 see EOF during an
   aborted close without calling a platform's socket API or waiting for IO. */
static LIBSSH2_RECV_FUNC(nc_ssh_end_read) {
    (void)socket; (void)buffer; (void)length; (void)flags; (void)abstract;
    return 0;
}
static LIBSSH2_SEND_FUNC(nc_ssh_end_write) {
    (void)socket; (void)buffer; (void)length; (void)flags; (void)abstract;
    return -1;
}
static void nc_ssh_drop(NcSsh *s) {
    nc_ssh_clear(s);
    if (s->session) {
        /* Cancellation must never wait for a peer to acknowledge CLOSE. */
        libssh2_session_callback_set2(s->session,LIBSSH2_CALLBACK_RECV,(libssh2_cb_generic *)nc_ssh_end_read);
        libssh2_session_callback_set2(s->session,LIBSSH2_CALLBACK_SEND,(libssh2_cb_generic *)nc_ssh_end_write);
        libssh2_session_free(s->session);
        s->session=NULL; s->channel=NULL;
    }
    if (s->easy && s->multi) curl_multi_remove_handle(s->multi,s->easy);
    if (s->easy) curl_easy_cleanup(s->easy);
    if (s->multi) curl_multi_cleanup(s->multi);
    s->easy=NULL; s->multi=NULL;
}
static void nc_ssh_free(NcSsh *s) {
    nc_ssh_drop(s);
    for (int i=0;i<1024;i++) free(s->lines[i]);
    nc_ssh_zero(s,sizeof *s);
    free(s);
}

static NcProfile nc_ssh_draft, nc_ssh_row;
static NcProfile *nc_ssh_profile(int row) { return row?&nc_ssh_row:&nc_ssh_draft; }
static void nc_ssh_copy(NcProfile *to,const NcProfile *from) {
    if (from) *to=*from;
    else memset(to,0,sizeof *to);
}
static void nc_ssh_field(NcProfile *p,int field,int k,const char *text) {
    if (!field) nc_ssh_edit(p->address,sizeof p->address,k,text);
    if (field==1) nc_ssh_edit(p->name,129,k,text);
    if (field==2) nc_ssh_edit(p->key,sizeof p->key,k,text);
}
/* A single review line. Keep control bytes, C1 and bidi overrides out of
   both the preview and the user's editable copy. */
static int nc_ssh_plain(const char *text) {
    if (!text || !*text || strlen(text)>=4096) return 0;
    const unsigned char *p=(const unsigned char *)text;
    for (;*p;p++) {
        if (*p<32 || *p==127 || (*p==194 && p[1]<160)) return 0;
        if (*p==226 && ((p[1]==128 && p[2]>=168 && p[2]<=174) ||
                        (p[1]==129 && p[2]>=166 && p[2]<=169))) return 0;
    }
    return 1;
}
static int nc_ssh_focus;
static int nc_ssh_bracket(int byte);
static void nc_ssh_target(int id) {
#if !defined(NC_GUI) && !defined(_WIN32) && defined(LMX_COMMANDER_LINUX_H)
    nc_bracket=id?nc_ssh_bracket:NULL;
    if (!!nc_ssh_focus!=!!id && !nc_plain) fputs(id?"\033[?2004h":"\033[?2004l",stdout);
#endif
    nc_ssh_focus=id;
}
static char *nc_ssh_tail(char *p,int w) {
    int n=(int)strlen(p);
    if (n<w || w<2) return p;
    p+=n-w+1;
    while ((*p&192)==128) p++;
    return p;
}
static char nc_ssh_paste[65536], nc_ssh_preview[65536];
static void nc_ssh_discard(void) {
    nc_ssh_zero(nc_ssh_paste,sizeof nc_ssh_paste);
    nc_ssh_zero(nc_ssh_preview,sizeof nc_ssh_preview);
}
int nc_ssh_clipboard(const char *text) {
    if (!nc_ssh_focus) return 0;
    nc_ssh_discard();
    if (nc_ssh_focus==-1 || !text || !*text) return 1523;
    if (strlen(text)>=sizeof nc_ssh_paste) return 1524;
    char *p=nc_ssh_paste;
    for (;*text;text++) {
        if (*text=='\r' || *text=='\n') {
            if (*text=='\r' && text[1]=='\n') text++;
            *p++='\r';
        } else if ((unsigned char)*text<32 || *text==127) {
            nc_ssh_discard();
            return 1524;
        } else *p++=*text;
    }
    return strchr(nc_ssh_paste,'\r')?1522:1520;
}
/* The POSIX terminal port feeds a bracketed paste one byte at a time.
   Always consume the closing marker, even when rejecting a long paste. */
static int nc_ssh_bracket(int byte) {
    static char tail[6];
    static size_t used;
    static int rejected;
    if (byte<0) {
        used=0; rejected=0;
        nc_ssh_discard();
        return 0;
    }
    memmove(tail,tail+1,5);
    tail[5]=(char)byte;
    if (used<sizeof nc_ssh_preview-1) nc_ssh_preview[used++]=(char)byte;
    else rejected=1;
    if (!byte) rejected=1;
    if (used<6 || memcmp(tail,"\033[201~",6)) return 0;
    if (rejected) { nc_ssh_discard(); return 1524; }
    nc_ssh_preview[used-6]=0;
    char *copy=strdup(nc_ssh_preview);
    if (!copy) return 1524;
    int code=nc_ssh_clipboard(copy);
    nc_ssh_zero(copy,strlen(copy));
    free(copy);
    return code;
}
static char *nc_ssh_review(void) {
    strcpy(nc_ssh_preview,nc_ssh_paste);
    for (char *p=nc_ssh_preview;*p;p++) if (*p=='\r') *p='\n';
    return nc_ssh_preview;
}
#endif
