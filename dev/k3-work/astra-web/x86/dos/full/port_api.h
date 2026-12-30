#ifndef LMX_DOS_ENDPOINT_H
#define LMX_DOS_ENDPOINT_H
/* No owner-authenticated pipe on single-user DOS. Refuse requests for
   this transport, without exposing local actions over a TCP listener. */
static int nc_dos_pipe_open(void) {
    return getenv("LMX_COMMANDER_PIPE")||getenv("LMX_COMMANDER_SOCKET")?-1:0;
}
static void nc_dos_pipe_close(void) {}
static void nc_dos_pipe_drop(void) {}
static int nc_dos_pipe_accepted(void) { return 0; }
static int nc_dos_pipe_io(char *data,int count,int write_mode) {
    (void)data;(void)count;(void)write_mode;errno=ENOSYS;return -1;
}
#endif
