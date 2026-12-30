#ifndef NC_DB_RIGHTS_H
#define NC_DB_RIGHTS_H
#include <port_db_catalogue.h>
#include <sodium/crypto_pwhash.h>
#include <sodium/utils.h>
#include <sqlite3.h>

/* The portable data directory owns this registry. It contains unencrypted
 * grants, never the root verifier. No remembered "unlocked" session. */
#define NC_ROOT_FILE "root.argon2id"
static char *nc_rights_problem;
static int nc_rights_fail(char *message) { nc_rights_problem=message; return 0; }
static char *nc_rights_error(void) { return nc_rights_problem?nc_rights_problem:"Реестр прав недоступен"; }
static void nc_rights_wipe(char *text,int length) {
    if (text && length>0) sodium_memzero(text,(size_t)length);
}
static int nc_rights_encoded(int dir,char *encoded) {
    if (dir<0 || sodium_init()<0) return -1;
    int fd=openat(dir,NC_ROOT_FILE,O_RDONLY|O_NOFOLLOW|O_CLOEXEC|O_NONBLOCK);
    if (fd<0) return errno==ENOENT?0:-1;
    CmdFsStat st;
    int ok=fstat(fd,&st)==0 && S_ISREG(st.st_mode) && st.st_size>0 &&
        st.st_size<crypto_pwhash_STRBYTES;
#ifndef _WIN32
    if (ok && ((st.st_mode&077)!=0 || st.st_uid!=geteuid())) ok=0;
#endif
    if (ok) {
        int size=(int)st.st_size;
        ok=read(fd,encoded,(unsigned)size)==size && !memchr(encoded,0,size);
        encoded[size]=0;
    }
    close(fd);
    /* Match the existing MixSodium interactive profile before verification. */
    if (!ok || strncmp(encoded,"$argon2id$",10) ||
        crypto_pwhash_str_needs_rehash(encoded,crypto_pwhash_opslimit_interactive(),
                                              crypto_pwhash_memlimit_interactive())!=0) return -1;
    return 1;
}
static int nc_rights_ready(void) {
    char path[8192],hash[crypto_pwhash_STRBYTES]={0};
    int dir=nc_profile_open(path,1);
    int state=nc_rights_encoded(dir,hash);
    if (dir>=0) close(dir);
    sodium_memzero(hash,sizeof hash);
    if (state<0) nc_rights_fail("Не удалось прочитать профиль root");
    return state;
}
static int nc_rights_verify(const char *password) {
    char path[8192],hash[crypto_pwhash_STRBYTES]={0};
    int dir=nc_profile_open(path,0);
    int state=nc_rights_encoded(dir,hash);
    if (dir>=0) close(dir);
    int ok=state==1 && password && *password && strlen(password)<=255 &&
        !crypto_pwhash_str_verify(hash,password,strlen(password));
    sodium_memzero(hash,sizeof hash);
    return ok?1:nc_rights_fail(state==1?"Неверный пароль root":"Профиль root недоступен");
}
static sqlite3 *nc_rights_open(int create) {
    char path[8192];
    sqlite3 *db=NULL;
    if (!nc_db_profile_file(path,"rights.sqlite3")) return NULL;
#ifdef _WIN32
    char *file=path+1;
#else
    char *file=path;
#endif
    int flags=(create?(SQLITE_OPEN_READWRITE|SQLITE_OPEN_CREATE):SQLITE_OPEN_READONLY);
    if (sqlite3_open_v2(file,&db,flags|SQLITE_OPEN_PRIVATECACHE|SQLITE_OPEN_NOFOLLOW,NULL)!=SQLITE_OK)
        goto failed;
    sqlite3_busy_timeout(db,1500);
    if (sqlite3_exec(db,"PRAGMA trusted_schema=OFF",NULL,NULL,NULL)!=SQLITE_OK) goto failed;
    if (create && sqlite3_exec(db,
        "BEGIN IMMEDIATE;"
        "CREATE TABLE IF NOT EXISTS lmx_rights("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, realm TEXT NOT NULL, document TEXT NOT NULL,"
        "object TEXT NOT NULL, subject TEXT NOT NULL, role TEXT NOT NULL,"
        "ceiling INTEGER NOT NULL CHECK(ceiling BETWEEN 1 AND 7),"
        "mask INTEGER NOT NULL CHECK(mask BETWEEN 1 AND 7 AND (mask & ceiling)=mask),"
        "revoked INTEGER NOT NULL DEFAULT 0 CHECK(revoked IN(0,1)));"
        "CREATE UNIQUE INDEX IF NOT EXISTS lmx_active ON lmx_rights(realm,document,object,subject)"
        " WHERE revoked=0;",NULL,NULL,NULL)!=SQLITE_OK) goto failed;
    return db;
failed:
    sqlite3_close(db);
    return NULL;
}
static int nc_rights_finish(sqlite3 *db,int ok) {
    if (ok && sqlite3_exec(db,"COMMIT",NULL,NULL,NULL)!=SQLITE_OK) ok=0;
    if (!ok) sqlite3_exec(db,"ROLLBACK",NULL,NULL,NULL);
    sqlite3_close(db);
    return ok?1:nc_rights_fail("Не удалось сохранить права");
}
static int nc_rights_password(const char *old,const char *next) {
    if (!next || !*next || strlen(next)>255) return nc_rights_fail("Нужен непустой пароль root");
    char path[8192],tmp[96],hash[crypto_pwhash_STRBYTES]={0};
    int dir=nc_profile_open(path,1);
    if (dir<0) return nc_rights_fail("Профиль недоступен");
    sqlite3 *db=nc_rights_open(1);
    if (!db) { close(dir); return nc_rights_fail("Реестр прав недоступен"); }
    int state=nc_rights_encoded(dir,hash);
    int ok=state==1 ? old && *old && !crypto_pwhash_str_verify(hash,old,strlen(old))
                    : state==0 && (!old || !*old);
    if (!ok) {
        close(dir);
        sodium_memzero(hash,sizeof hash);
        nc_rights_finish(db,0);
        return nc_rights_fail(state==1?"Неверный пароль root":"Профиль root недоступен");
    }
    ok=!crypto_pwhash_str_alg(hash,next,strlen(next),crypto_pwhash_opslimit_interactive(),
        crypto_pwhash_memlimit_interactive(),crypto_pwhash_alg_argon2id13());
    int fd=-1;
    if (ok) for (int i=0;i<32;i++) {
        snprintf(tmp,sizeof tmp,".root-%lu-%d.tmp",(unsigned long)getpid(),i);
        fd=openat(dir,tmp,O_CREAT|O_EXCL|O_WRONLY|O_CLOEXEC|O_NOFOLLOW,0600);
        if (fd>=0 || errno!=EEXIST) break;
    }
    ok=fd>=0;
    if (ok) {
        int n=(int)strlen(hash);
        ok=write(fd,hash,(unsigned)n)==n && fsync(fd)==0;
        if (close(fd)) ok=0;
        if (ok) ok=state ? renameat(dir,tmp,dir,NC_ROOT_FILE)==0 :
                            nc_rename_exclusive(dir,tmp,dir,NC_ROOT_FILE)==0;
        if (!ok) unlinkat(dir,tmp,0);
    }
    sodium_memzero(hash,sizeof hash);
    close(dir);
    return nc_rights_finish(db,ok);
}

typedef struct { char fields[9][256]; } NcLocalGrant;
static NcLocalGrant *nc_rights_rows;
static int nc_rights_size;
static int nc_rights_count(void) {
    sqlite3 *db=nc_rights_open(0);
    sqlite3_stmt *s=NULL;
    free(nc_rights_rows);
    nc_rights_rows=NULL;
    nc_rights_size=0;
    if (!db) return 0;
    int rc=sqlite3_prepare_v2(db,"SELECT realm,document,object,subject,role,ceiling,mask,"
        "CASE WHEN revoked=0 THEN 'активно' ELSE 'отозвано' END,id FROM lmx_rights ORDER BY id DESC",-1,&s,NULL);
    int capacity=0;
    while (rc==SQLITE_OK && sqlite3_step(s)==SQLITE_ROW) {
        if (nc_rights_size==capacity) {
            if (capacity>=65536) break;
            int n=capacity?capacity*2:16;
            NcLocalGrant *rows=realloc(nc_rights_rows,n*sizeof *rows);
            if (!rows) break;
            nc_rights_rows=rows;
            capacity=n;
        }
        NcLocalGrant *item=nc_rights_rows+nc_rights_size++;
        for (int i=0;i<9;i++) {
            const char *text=(const char *)sqlite3_column_text(s,i);
            snprintf(item->fields[i],256,"%s",text?text:"");
        }
    }
    sqlite3_finalize(s);
    sqlite3_close(db);
    return nc_rights_size;
}
static char *nc_rights_field(int row,int field) {
    if (row<0 || row>=nc_rights_size || field<0 || field>=9) return "";
    return nc_rights_rows[row].fields[field];
}
/* Serialize password rotation and changes to the set of assignments. */
static sqlite3 *nc_rights_begin(const char *password) {
    if (nc_rights_ready()!=1) { nc_rights_fail("Профиль root недоступен"); return NULL; }
    sqlite3 *db=nc_rights_open(1);
    if (!db) { nc_rights_fail("Реестр прав недоступен"); return NULL; }
    if (nc_rights_verify(password)) return db;
    sqlite3_exec(db,"ROLLBACK",NULL,NULL,NULL);
    sqlite3_close(db);
    return NULL;
}
static int nc_rights_set(const char *realm,const char *document,const char *object,
                         const char *subject,const char *role,int ceiling,int mask,const char *password) {
    const char *fields[]={realm,document,object,subject,role};
    for (int i=0;i<5;i++) {
        const char *v=fields[i];
        if (!v || !v[strspn(v," \t\r\n")] || strlen(v)>255 || strpbrk(v,"\r\n\t"))
            return nc_rights_fail("Укажите точный адрес, пользователя и роль");
    }
    if (ceiling<1 || ceiling>7 || mask<1 || (mask&ceiling)!=mask)
        return nc_rights_fail("Права выходят за пределы роли");
    sqlite3 *db=nc_rights_begin(password);
    if (!db) return 0;
    /* Replacing one exact assignment revokes the previous grant, never
     * another subject, adjacent table or document with a common prefix. */
    int ok=1;
    for (int insert=0;insert<2 && ok;insert++) {
        sqlite3_stmt *s=NULL;
        ok=sqlite3_prepare_v2(db,insert?
            "INSERT INTO lmx_rights(realm,document,object,subject,role,ceiling,mask) VALUES(?,?,?,?,?,?,?)":
            "UPDATE lmx_rights SET revoked=1 WHERE realm=? AND document=? AND object=? AND subject=? AND revoked=0",
            -1,&s,NULL)==SQLITE_OK;
        for (int i=0;ok && i<(insert?5:4);i++)
            ok=sqlite3_bind_text(s,i+1,fields[i],-1,SQLITE_STATIC)==SQLITE_OK;
        if (ok && insert) ok=sqlite3_bind_int(s,6,ceiling)==SQLITE_OK && sqlite3_bind_int(s,7,mask)==SQLITE_OK;
        if (ok) ok=sqlite3_step(s)==SQLITE_DONE;
        sqlite3_finalize(s);
    }
    return nc_rights_finish(db,ok);
}
static int nc_rights_revoke(const char *id,const char *password) {
    if (!id || !*id || strspn(id,"0123456789")!=strlen(id)) return nc_rights_fail("Не задано назначение");
    sqlite3 *db=nc_rights_begin(password);
    if (!db) return 0;
    sqlite3_stmt *s=NULL;
    int ok=sqlite3_prepare_v2(db,"UPDATE lmx_rights SET revoked=1 WHERE id=? AND revoked=0",-1,&s,NULL)==SQLITE_OK &&
        sqlite3_bind_text(s,1,id,-1,SQLITE_STATIC)==SQLITE_OK && sqlite3_step(s)==SQLITE_DONE && sqlite3_changes(db)==1;
    sqlite3_finalize(s);
    return nc_rights_finish(db,ok);
}
#endif
