#ifndef LMX_COMMANDER_ROOTS_H
#define LMX_COMMANDER_ROOTS_H
/* System calls may block on a removable volume or a disconnected share.
 * One worker owns its inputs and constructs a private, immutable snapshot.
 * Only the UI thread merges that snapshot with authenticated machine names. */
#ifndef _WIN32
#include <pthread.h>
#endif

static int nr_equal(const char *a,const char *b) {
#ifdef _WIN32
    return !_stricmp(a,b);
#else
    return !strcmp(a,b);
#endif
}

static int nr_add(cJSON *list,const char *path,const char *label,int volume) {
    char key[8192];
    if (!path || path[0]!='/') return 1;
    size_t n=0;
    for (const char *s=path;*s;s++) {
        if ((unsigned char)*s<32 || *s==127 || n>=sizeof key-1) return 1;
        if (*s=='/' && n && key[n-1]=='/') continue;
        key[n++]=*s;
    }
    if (n>1 && key[n-1]=='/') n--;
    key[n]=0;
    if (n<2 && !label) return 1; /* Only an explicit root may add "/". */
    cJSON *row;
    cJSON_ArrayForEach(row,list) {
        if (nr_equal(nm_string(row,"local"),key)) {
            if (volume && !cJSON_HasObjectItem(row,"volume"))
                return cJSON_AddTrueToObject(row,"volume")!=NULL;
            return 1;
        }
    }
    row=cJSON_CreateObject();
    if (!row || !cJSON_AddStringToObject(row,"local",key) ||
        !cJSON_AddStringToObject(row,"name",label?label:key) ||
        (volume && !cJSON_AddTrueToObject(row,"volume")) || !cJSON_AddItemToArray(list,row)) {
        cJSON_Delete(row);
        return 0;
    }
    return 1;
}

#if defined(__ANDROID__)
#include "port_roots_android.h"
#else
#ifdef _WIN32
#include "win/port_roots.h"
#else
#include "port_roots_posix.h"
#endif
static int nr_initial(cJSON *list) {
    return nr_add(list,"/","Local /",1);
}
static int nr_bookmark(cJSON *list,const char *path) {
    CmdFsStat st;
    return stat(path,&st) || !S_ISDIR(st.st_mode) || nr_add(list,path,NULL,0);
}
#endif

static cJSON *nr_local,*nr_peers;
static struct {
    cJSON *paths,*result;
    int running,again;
#ifdef _WIN32
    HANDLE thread;
#endif
} nr_job;

static void nr_scan(void) {
    cJSON *list=cJSON_CreateArray(),*path;
    int ok=list && nr_discover(list);
    cJSON_ArrayForEach(path,nr_job.paths) {
        if (ok) ok=nr_bookmark(list,path->valuestring);
    }
    cJSON_Delete(nr_job.paths);
    nr_job.paths=NULL;
    if (!ok) { cJSON_Delete(list); list=NULL; }
    nr_job.result=list;
}

#if defined(__wasi__)
/* Preview 1 runs the dispatcher in one Node worker. Keep the same
 * ownership and merge points, completing the scan in this turn. */
static int nr_launch(void) { nr_scan(); return 1; }
static int nr_done(void) { return nr_job.running; }
#elif defined(_WIN32)
static DWORD WINAPI nr_worker(void *arg) {
    (void)arg;
    nr_scan();
    return 0;
}
static int nr_launch(void) {
    nr_job.thread=CreateThread(NULL,0,nr_worker,NULL,0,NULL);
    return nr_job.thread!=NULL;
}
static int nr_done(void) {
    if (WaitForSingleObject(nr_job.thread,0)!=WAIT_OBJECT_0) return 0;
    CloseHandle(nr_job.thread);
    return 1;
}
#else
static pthread_mutex_t nr_lock=PTHREAD_MUTEX_INITIALIZER;
static int nr_ready;
static void *nr_worker(void *arg) {
    (void)arg;
    nr_scan();
    pthread_mutex_lock(&nr_lock);
    nr_ready=1;
    pthread_mutex_unlock(&nr_lock);
    return NULL;
}
static int nr_launch(void) {
    pthread_t t;
    if (pthread_create(&t,NULL,nr_worker,NULL)) return 0;
    pthread_detach(t);
    return 1;
}
static int nr_done(void) {
    pthread_mutex_lock(&nr_lock);
    int done=nr_ready;
    nr_ready=0;
    pthread_mutex_unlock(&nr_lock);
    return done;
}
#endif

/* The caller may remove a bookmark or close the panel during discovery.
 * Coalesce concurrent refreshes, keeping the newest set of bookmarks. */
static int nr_start(char **paths,int count) {
    if (nr_job.running) { nr_job.again=1; return 1; }
    nr_job.paths=cJSON_CreateStringArray((const char *const *)paths,count);
    if (!nr_job.paths && count) return 0;
    if (!nr_launch()) {
        cJSON_Delete(nr_job.paths);
        nr_job.paths=NULL;
        return 0;
    }
    nr_job.running=1;
    return 1;
}

static int nr_collect(char **paths,int count) {
    if (!nr_job.running || !nr_done()) return 0;
    nr_job.running=0;
    cJSON *list=nr_job.result;
    nr_job.result=NULL;
    if (nr_job.again) {
        nr_job.again=0;
        nr_start(paths,count);
    }
    if (!list || cJSON_Compare(nr_local,list,1)) { cJSON_Delete(list); return 0; }
    cJSON_Delete(nr_local);
    nr_local=list;
    return 1;
}

static void nr_close(void) {
    cJSON_Delete(nr_local);
    cJSON_Delete(nr_peers);
    nr_local=nr_peers=NULL;
    /* Never wait on a stalled mount when leaving the application. */
    if (nr_job.running && nr_done()) {
        cJSON_Delete(nr_job.result);
        nr_job.result=NULL;
        nr_job.running=0;
    }
}

static int nr_boundary(const char *dir,const char *entry) {
    if (!strcmp(dir,"/") || (entry && nr_equal(dir,entry))) return 1;
#ifdef _WIN32
    if (dir[0]=='/' && dir[1] && dir[2]==':' && !dir[3]) return 1;
#endif
    cJSON *row;
    cJSON_ArrayForEach(row,nr_local)
        if (cJSON_HasObjectItem(row,"volume") && nr_equal(nm_string(row,"local"),dir)) return 1;
    return 0;
}

/* A shortcut is a boundary only on the panel that entered through it.
 * Ordinary navigation through e.g. ~/Documents still leads up to ~. */
static char *nr_keep(char *entry,const char *dir) {
    if (entry) {
        size_t n=strlen(entry);
        if (strncmp(dir,entry,n) || (dir[n] && dir[n]!='/')) { free(entry); return NULL; }
    }
    return entry;
}
#endif
