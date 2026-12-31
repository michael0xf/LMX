/* Host test, from the repository root (plain Linux, no emulator needed):
 * n=docs/com.mtk.map/lmx_commander/native
 * v=third_party/lmx_c99_compact/vendor/cjson
 * cc -std=c99 -D_GNU_SOURCE -I"$n" -I"$v" "$n/tests/roots_android.c" \
 *    "$v/cJSON.c" -lm -pthread -o /tmp/roots-android && /tmp/roots-android
 */
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <unistd.h>
#ifndef __ANDROID__
#define __ANDROID__ 1
#endif
#include "../port_machine.h"

int main(void) {
    char dir[]="/tmp/lmx-android-roots-XXXXXX";
    char empty[256],alias[256],blocked[256],missing[256],row[4128];
    assert(mkdtemp(dir));
    snprintf(empty,sizeof empty,"%s/пустой каталог с длинным именем",dir);
    snprintf(alias,sizeof alias,"%s/link",dir);
    snprintf(blocked,sizeof blocked,"%s/private",dir);
    snprintf(missing,sizeof missing,"%s/missing",dir);
    assert(!mkdir(empty,0500) && !symlink(empty,alias) && !mkdir(blocked,0000));
    assert(!setenv("HOME",dir,1));

    /* No implicit "/" before the scan, even when the host can list it. */
    NmDir *initial=nm_places();
    assert(initial && !cJSON_GetArraySize(initial->list) && !nm_item(initial,0));
    nm_drop(initial);

    nr_local=cJSON_CreateArray();
    assert(nr_local && nr_discover(nr_local));
    assert(!strcmp(nm_string(cJSON_GetArrayItem(nr_local,0),"name"),"home"));
    int count=cJSON_GetArraySize(nr_local);
    assert(count==1 || (count==2 &&
        !strcmp(nm_string(cJSON_GetArrayItem(nr_local,1),"local"),"/")));
    assert(nr_bookmark(nr_local,missing) && nr_bookmark(nr_local,"/dev/null"));
    if (access(blocked,R_OK|X_OK)) assert(nr_bookmark(nr_local,blocked));
    assert(cJSON_GetArraySize(nr_local)==count);

    /* A readable, empty, read-only directory survives; a symlink alias
     * and repeated bookmarks for it do not produce more rows. */
    assert(nr_bookmark(nr_local,empty) && nr_bookmark(nr_local,alias));
    assert(nr_bookmark(nr_local,empty) && nr_bookmark(nr_local,dir));
    assert(cJSON_GetArraySize(nr_local)==count+1);
    assert(nr_boundary(dir,NULL) && !nr_boundary(empty,NULL) && nr_boundary(empty,empty));

    NmDir *before=nm_places();
    assert(before && nm_place(before,"peer","peer"));
    assert(!strcmp(nm_string(nm_item(before,0),"local"),dir));
    assert(nm_row(before,count,row)>0 && strstr(row,empty));
    assert(nm_selection(before,NULL,0,empty)==count);
    cJSON_DeleteItemFromArray(nr_local,0);
    NmDir *after=nm_places();
    assert(after && nm_place(after,"peer","peer"));
    assert(nm_selection(after,before,count,NULL)==count-1);
    assert(nm_selection(after,before,count+1,NULL)==count);
    NmDir *remote=nm_new("peer","peer","",0);
    assert(remote && !nm_item(remote,0));
    assert(nm_row(remote,0,row)>0 && strstr(row,".."));
    nm_drop(remote);
    nm_drop(before);
    nm_drop(after);
    nr_close();
    assert(!unlink(alias) && !rmdir(empty) && !rmdir(blocked) && !rmdir(dir));
    return 0;
}
