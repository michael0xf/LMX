/* Exercise connection setup and queries without a server or a network socket. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <trilogy.h>

static const char query[] = "SELECT 'A17' AS x UNION ALL SELECT '' UNION ALL SELECT NULL";
static const uint8_t reply[] = {
    1, 0, 0, 1, 1,                                    /* one column */
    23, 0, 0, 2, 3, 'd', 'e', 'f', 0, 0, 0, 1, 'x', 0,
    12, 45, 0, 12, 0, 0, 0, 0xfd, 0, 0, 0, 0, 0,    /* VAR_STRING */
    5, 0, 0, 3, 0xfe, 0, 0, 2, 0,                     /* end of columns */
    4, 0, 0, 4, 3, 'A', '1', '7',
    1, 0, 0, 5, 0,                                    /* empty string */
    1, 0, 0, 6, 0xfb,                                 /* SQL NULL */
    5, 0, 0, 7, 0xfe, 0, 0, 2, 0                      /* end of rows */
};

static ssize_t capture(trilogy_sock_t *sock, const void *data, size_t size)
{
    const uint8_t header[] = {sizeof(query), 0, 0, 0, 3}; /* COM_QUERY */
    (void)sock;
    if (size != sizeof(header) + sizeof(query) - 1 ||
        memcmp(data, header, sizeof(header)) ||
        memcmp((const uint8_t *)data + sizeof(header), query, sizeof(query) - 1))
        return TRILOGY_ERR;
    return (ssize_t)size;
}

static ssize_t receive(trilogy_sock_t *sock, void *data, size_t size)
{
    size_t *offset = sock->opts.privdata;
    size_t left = sizeof(reply) - *offset;
    if (size > left) size = left;
    memcpy(data, reply + *offset, size);
    *offset += size;
    return (ssize_t)size;
}

static int close_transport(trilogy_sock_t *sock)
{
    (void)sock;
    return TRILOGY_OK;
}

struct greeting {
    int tls, read;
    size_t sent;
};

static ssize_t hello(trilogy_sock_t *sock, void *data, size_t size)
{
    struct greeting *g = sock->opts.privdata;
    uint8_t packet[] = {
        0, 0, 0, 0, 10, '8', 0, 1, 0, 0, 0,       /* version and connection id */
        1, 2, 3, 4, 5, 6, 7, 8, 0,
        0, (uint8_t)(g->tls ? 0x8a : 0x82), 45, 2, 0, 8, 0, 21,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 0,
        'm','y','s','q','l','_','n','a','t','i','v','e','_','p','a','s','s','w','o','r','d',0
    };
    if (g->read || size < sizeof packet) return TRILOGY_ERR;
    g->read = 1;
    packet[0] = (uint8_t)(sizeof packet - 4);
    memcpy(data, packet, sizeof packet);
    return (ssize_t)sizeof packet;
}

static ssize_t request(trilogy_sock_t *sock, const void *data, size_t size)
{
    struct greeting *g = sock->opts.privdata;
    const uint8_t *packet = data;
    /* Only a 32-byte SSLRequest with its four-byte header may precede TLS. */
    if (size != 36 || packet[0] != 32 || packet[3] != 1 || !(packet[5] & 8))
        return TRILOGY_ERR;
    g->sent += size;
    return (ssize_t)size;
}

static int tls_refused(int offered)
{
    struct greeting g = {.tls = offered};
    trilogy_sockopt_t options = {
        .hostname = "localhost", .username = "reader", .privdata = &g,
        .ssl_mode = TRILOGY_SSL_VERIFY_IDENTITY,
        .ssl_ca = "/dev/null/missing.pem" /* fail locally before the TLS exchange */
    };
    trilogy_conn_t conn;
    if (trilogy_init(&conn) != TRILOGY_OK) return 0;
    trilogy_sock_t *sock = trilogy_sock_new(&options);
    if (!sock) {
        trilogy_free(&conn);
        return 0;
    }
    sock->connect_cb = close_transport; /* a successful no-op */
    sock->read_cb = hello;
    sock->write_cb = request;
    int rc = trilogy_connect_sock(&conn, sock);
    trilogy_free(&conn);
    return g.read && (offered ? rc == TRILOGY_OPENSSL_ERR && g.sent == 36
                              : rc == TRILOGY_UNSUPPORTED && g.sent == 0);
}

#define CHECK(test) do { if (!(test)) { fprintf(stderr, "Failed: %s\n", #test); goto cleanup; } } while (0)

int main(void)
{
    size_t offset = 0;
    trilogy_sock_t transport = {
        .read_cb = receive, .write_cb = capture, .close_cb = close_transport,
        .opts = {.privdata = &offset}
    };
    trilogy_conn_t client;
    trilogy_column_t column;
    trilogy_value_t value;
    uint64_t columns = 0;
    int result = 1;

    if (trilogy_init(&client) != TRILOGY_OK) return 1;
    client.socket = &transport;
    client.capabilities = TRILOGY_CAPABILITIES_PROTOCOL_41;
    CHECK(tls_refused(0));
    CHECK(tls_refused(1));
    CHECK(trilogy_query(&client, query, sizeof(query) - 1, &columns) == TRILOGY_HAVE_RESULTS);
    CHECK(columns == 1);
    CHECK(trilogy_read_full_column(&client, &column) == TRILOGY_OK);
    CHECK(column.name_len == 1 && column.name[0] == 'x' && column.type == TRILOGY_TYPE_VAR_STRING);
    CHECK(trilogy_read_full_row(&client, &value) == TRILOGY_OK);
    CHECK(!value.is_null && value.data_len == 3 && !memcmp(value.data, "A17", 3));
    CHECK(trilogy_read_full_row(&client, &value) == TRILOGY_OK);
    CHECK(!value.is_null && value.data_len == 0);
    CHECK(trilogy_read_full_row(&client, &value) == TRILOGY_OK);
    CHECK(value.is_null);
    CHECK(trilogy_read_full_row(&client, &value) == TRILOGY_EOF);
    CHECK(offset == sizeof(reply));
    result = 0;
cleanup:
    trilogy_free(&client);
    return result;
}
