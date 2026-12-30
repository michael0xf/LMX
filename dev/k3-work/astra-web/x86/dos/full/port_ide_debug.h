#ifndef NC_PORT_IDE_DEBUG_H
#define NC_PORT_IDE_DEBUG_H
/* A synchronous DOS child cannot accept private RPC from its suspended
   parent. Leave editing, evaluation and Run available independently. */
static int nc_dbg_token(const char *s) {return s && !strncmp(s,"-d",2) && isdigit((unsigned char)s[2]);}
static int nc_dbg_child(const char *s) { (void)s;return 0; }
static char *nc_dbg_prepare(size_t n) { (void)n;return NULL; }
static const char *nc_dbg_error(void) {return "Live debugging needs a private channel. Use Run on DOS.";}
static int nc_dbg_poll(void) {return -1;}
static int nc_dbg_send(const char *s) {(void)s;return 0;}
static const char *nc_dbg_reply(void) {return NULL;}
static void nc_dbg_commit(void) {}
static void nc_dbg_close(void) {}
#endif
