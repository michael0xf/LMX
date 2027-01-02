/* Nonblocking UDP mailboxes for applications that supply their own
 * datagram transport. No host networking or ambient resolver access. */
struct mailbox {
    int active;
    struct sockaddr_storage address;
    ares_socklen_t address_len;
    unsigned char *request, *reply;
    size_t request_len, reply_len;
};
#define MAILBOX_COUNT 16
static struct mailbox boxes[MAILBOX_COUNT];

static struct mailbox *lookup_box(ares_socket_t socket)
{
    if (socket > 0 && socket <= MAILBOX_COUNT && boxes[socket-1].active)
        return &boxes[socket-1];
    errno = EBADF;
    return NULL;
}

static ares_socket_t default_asocket(int domain, int type, int protocol, void *data)
{
    if (type != SOCK_DGRAM || (domain != AF_INET && domain != AF_INET6)) {
        errno = EAFNOSUPPORT;
        return ARES_SOCKET_BAD;
    }
    for (int i = 0; i < MAILBOX_COUNT; i++) {
        if (boxes[i].active) continue;
        boxes[i].active = 1;
        return i + 1;
    }
    errno = EMFILE;
    return ARES_SOCKET_BAD;
}

static int default_aclose(ares_socket_t socket, void *data)
{
    struct mailbox *box = lookup_box(socket);
    if (!box) return -1;
    free(box->request);
    free(box->reply);
    memset(box, 0, sizeof(*box));
    return 0;
}

static int default_asetsockopt(ares_socket_t socket, ares_socket_opt_t opt,
                               const void *val, ares_socklen_t len, void *data)
{
    errno = ENOPROTOOPT;
    return -1;
}

static int default_aconnect(ares_socket_t socket, const struct sockaddr *addr,
                            ares_socklen_t len, unsigned int flags, void *data)
{
    struct mailbox *box = lookup_box(socket);
    if (!box) return -1;
    if (!addr || !len || len > sizeof(box->address)) { errno = EINVAL; return -1; }
    memcpy(&box->address, addr, len);
    box->address_len = len;
    return 0;
}

static int enqueue(unsigned char **slot, size_t *size, const void *src, size_t len)
{
    if (*slot) { errno = EAGAIN; return -1; }
    if (!src || !len || len > 65535) { errno = EMSGSIZE; return -1; }
    *slot = malloc(len);
    if (!*slot) { errno = ENOMEM; return -1; }
    memcpy(*slot, src, len);
    *size = len;
    return (int)len;
}

static int dequeue(unsigned char **slot, size_t *size, void *dest, size_t len)
{
    if (!*slot) { errno = EAGAIN; return -1; }
    if (!dest || len < *size) { errno = EMSGSIZE; return -1; }
    int n = (int)*size;
    memcpy(dest, *slot, *size);
    free(*slot);
    *slot = NULL;
    *size = 0;
    return n;
}

static ares_ssize_t default_asendto(ares_socket_t socket, const void *buf,
    size_t len, int flags, const struct sockaddr *addr, ares_socklen_t size, void *data)
{
    struct mailbox *box = lookup_box(socket);
    if (!box) return -1;
    if (addr && default_aconnect(socket, addr, size, 0, data)) return -1;
    return enqueue(&box->request, &box->request_len, buf, len);
}

static ares_ssize_t default_arecvfrom(ares_socket_t socket, void *buf, size_t len,
    int flags, struct sockaddr *addr, ares_socklen_t *size, void *data)
{
    struct mailbox *box = lookup_box(socket);
    if (!box) return -1;
    if (addr && size) {
        memcpy(addr, &box->address, *size < box->address_len ? *size : box->address_len);
        *size = box->address_len;
    }
    return dequeue(&box->reply, &box->reply_len, buf, len);
}

const struct sockaddr_storage *lmx_ares_destination(int socket)
{
    struct mailbox *box = lookup_box(socket);
    return box ? &box->address : NULL;
}

int lmx_ares_pull(int socket, void *buffer, size_t capacity)
{
    struct mailbox *box = lookup_box(socket);
    return box ? dequeue(&box->request, &box->request_len, buffer, capacity) : -1;
}

int lmx_ares_push(int socket, const void *buffer, size_t length)
{
    struct mailbox *box = lookup_box(socket);
    return box ? enqueue(&box->reply, &box->reply_len, buffer, length) : -1;
}

struct query_result { int status; ares_dns_record_t *record; };
static void finish_query(void *data, ares_status_t status, size_t timeouts,
                         const ares_dns_record_t *record)
{
    struct query_result *result = data;
    result->status = status;
    if (record && !(result->record = ares_dns_record_duplicate(record)))
        result->status = ARES_ENOMEM;
}

int lmx_ares_query(ares_channel_t *channel, const char *name,
                   ares_dns_rec_type_t type, struct query_result *result)
{
    result->status = -1;
    result->record = NULL;
    return ares_query_dnsrec(channel, name, ARES_CLASS_IN, type, finish_query, result, NULL);
}
