/* MPI rank 0 and rank 1 have separate address spaces and connect through
   two private anonymous pipes provided by the launcher. Each owns its
   library state. Without a peer this is a normal one-rank communicator. */
#include <windows.h>
static HANDLE incoming, outgoing;
static int my_rank;
static int transfer(HANDLE h, int sending, void *bytes, unsigned length) {
    unsigned char *cursor = bytes;
    while (length) {
        DWORD n;
        BOOL ok = sending ? WriteFile(h, cursor, length, &n, NULL)
                          : ReadFile(h, cursor, length, &n, NULL);
        if (!ok || !n) return MPI_ERR_IO;
        cursor += n;
        length -= n;
    }
    return MPI_SUCCESS;
}

static int exchange(int tag, const void *src, void *dst, int bytes) {
    if (bytes < 0 || !incoming || !outgoing) return MPI_ERR_IO;
    /* Alternate sender order so large requests cannot block both ranks
       waiting for the opposite end to drain a full pipe. */
    for (int sender = 0; sender < 2; ++sender) {
        int send = my_rank == sender;
        unsigned hdr[2] = {(unsigned)tag, src ? (unsigned)bytes : 0};
        HANDLE fd = send ? outgoing : incoming;
        if (transfer(fd, send, hdr, sizeof hdr)) return MPI_ERR_IO;
        if (!send && (hdr[0] != (unsigned)tag || hdr[1] != (dst ? (unsigned)bytes : 0)))
            return MPI_ERR_NOT_SAME;
        if (hdr[1] && transfer(fd, send, send ? (void *)src : dst, hdr[1]))
            return MPI_ERR_IO;
    }
    return MPI_SUCCESS;
}
