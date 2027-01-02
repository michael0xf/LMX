#include <errno.h>
#include <libssh2.h>
#include "transport.h"

static LIBSSH2_RECV_FUNC(receive_bytes)
{
    (void)socket; (void)flags;
    return stream_read(*abstract, buffer, length, -EAGAIN);
}

static LIBSSH2_SEND_FUNC(send_bytes)
{
    (void)socket; (void)flags;
    return stream_write(*abstract, buffer, length, -EAGAIN);
}

LIBSSH2_SESSION *lmx_ssh_open(struct lmx_stream *io)
{
    if (!io) return NULL;
    LIBSSH2_SESSION *session = libssh2_session_init_ex(NULL, NULL, NULL, io);
    if (!session) return NULL;
    libssh2_session_callback_set2(session, LIBSSH2_CALLBACK_RECV, (libssh2_cb_generic *)receive_bytes);
    libssh2_session_callback_set2(session, LIBSSH2_CALLBACK_SEND, (libssh2_cb_generic *)send_bytes);
    libssh2_session_set_blocking(session, 0);
    return session;
}
