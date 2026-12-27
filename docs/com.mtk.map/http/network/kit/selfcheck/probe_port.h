#ifndef KIT_PROBE_PORT
#define KIT_PROBE_PORT
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
/* Both a first line and a normal exit can require a complete kernel
   startup. In particular, mix init starts two processes sequentially. */
#if defined(__aarch64__) || defined(_M_ARM64)
#define SC_WAIT_MS 120000u
#else
#define SC_WAIT_MS 60000u
#endif
#ifdef SC_NO_AUDIO
#define SC_PLAYER_HINT "Audio playback requires"
#else
#define SC_PLAYER_HINT "Install player:"
#endif
#ifdef _WIN32
#define SC_PLAIN 0
#include "probe_win.h"
#else
#define SC_PLAIN 1
#include "probe_posix.h"
#endif

/* Small transcripts, not a terminal emulator. libvterm is only needed
   for the developer tests which inspect individual cells or colours. */
static char sc_data[7][131072];
static size_t sc_used[7];
static int sc_start(int slot,int tty,const char *rel,const char *home,
                    const char *verb,const char *ip,const char *port,const char *key) {
    sc_data[slot][0]=0; sc_used[slot]=0;
    return sc_spawn(slot,tty,rel,home,verb,ip,port,key);
}
static char *sc_expect(int slot,const char *needle,int line) {
    unsigned start=sc_tick();
    while (sc_tick()-start<SC_WAIT_MS) {
        char *hit=strstr(sc_data[slot],needle);
        if (hit && (!line || strchr(hit,'\n'))) return hit;
        int remaining=(int)(sizeof sc_data[slot]-1-sc_used[slot]);
        if (remaining<=0) break;
        int n=sc_receive(slot,sc_data[slot]+sc_used[slot],remaining);
        if (n<0) break;
        sc_used[slot]+=n;
        sc_data[slot][sc_used[slot]]=0;
    }
    return NULL;
}
static int sc_send(int slot,const char *line) {
    sc_data[slot][0]=0; sc_used[slot]=0;
    return sc_input(slot,line,(int)strlen(line));
}
static int sc_finish(void) {
    int ok=1;
    for (int slot=6; slot>0; --slot) if (!sc_stop(slot,1)) ok=0;
    return sc_remove() && ok;
}
#endif
