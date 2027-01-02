/* Local POSIX ranks use a private socketpair. Alternate sender order as in
 * the Windows pipe transport, including for messages larger than SO_SNDBUF. */
#include <sys/socket.h>
static int incoming = -1, outgoing = -1, my_rank;

static int transfer(int fd, int sending, void *data, size_t bytes) {
    unsigned char *cursor = data;
    while (bytes) {
        ssize_t n = sending ? send(fd, cursor, bytes, MSG_NOSIGNAL) : recv(fd, cursor, bytes, 0);
        if (n < 0 && errno == EINTR) continue;
        if (n <= 0) return MPI_ERR_IO;
        cursor += n;
        bytes -= n;
    }
    return MPI_SUCCESS;
}

static int exchange(int tag, const void *src, void *dst, int bytes) {
    if (bytes < 0 || incoming < 0 || outgoing < 0) return MPI_ERR_IO;
    for (int sender = 0; sender < 2; ++sender) {
        int sending = my_rank == sender;
        int fd = sending ? outgoing : incoming;
        int header[2] = {tag, src ? bytes : 0};
        if (transfer(fd, sending, header, sizeof header)) return MPI_ERR_IO;
        if (!sending && (header[0] != tag || header[1] != (dst ? bytes : 0)))
            return MPI_ERR_NOT_SAME;
        if (header[1] && transfer(fd, sending, sending ? (void *)src : dst, header[1]))
            return MPI_ERR_IO;
    }
    return MPI_SUCCESS;
}
