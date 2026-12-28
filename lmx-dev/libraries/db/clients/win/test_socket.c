#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <winsock2.h>
#include <trilogy.h>

#define CHECK(test) do { if (!(test)) { fprintf(stderr, "line %d failed %s wsa=%d\n", __LINE__, #test, WSAGetLastError()); return 1; } } while (0)

int main(void)
{
    /* Deliberately no WSAStartup here. Test the standalone client contract. */
    trilogy_sockopt_t opt = {0};
    opt.hostname = "127.0.0.1";
    opt.connect_timeout.tv_sec = opt.write_timeout.tv_sec = 1;
    opt.read_timeout.tv_usec = 45000;
    opt.keepalive_enabled = 1;
    trilogy_sock_t *client = trilogy_sock_new(&opt);
    CHECK(client);
    SOCKET server = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
    CHECK(server != INVALID_SOCKET);
    struct sockaddr_in address = {0};
    address.sin_family = AF_INET;
    address.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    CHECK(bind(server, (const struct sockaddr *)&address, sizeof address) == 0);
    int length = sizeof address;
    CHECK(getsockname(server, (struct sockaddr *)&address, &length) == 0);
    CHECK(listen(server, 1) == 0);
    opt.port = client->opts.port = ntohs(address.sin_port);
    CHECK(trilogy_sock_resolve(client) == TRILOGY_OK);
    CHECK(trilogy_sock_connect(client) == TRILOGY_OK);
    SOCKET peer = accept(server, NULL, NULL);
    CHECK(peer != INVALID_SOCKET);
    CHECK(closesocket(server) == 0);
    trilogy_sock_t *refused = trilogy_sock_new(&opt);
    CHECK(refused != NULL);
    CHECK(trilogy_sock_resolve(refused) == 0);
    CHECK(trilogy_sock_connect(refused) == TRILOGY_SYSERR);
    CHECK(trilogy_sock_close(refused) == 0);
    CHECK(trilogy_sock_check(client) == TRILOGY_OK);
    char buf[64];
    CHECK(trilogy_sock_read(client, buf, sizeof buf) == TRILOGY_AGAIN);
    CHECK(trilogy_sock_wait_read(client) == TRILOGY_TIMEOUT);
    CHECK(trilogy_sock_wait_write(client) == TRILOGY_OK);
    CHECK(trilogy_sock_write(client, "ping", 4) == 4);
    CHECK(recv(peer, buf, 4, MSG_WAITALL) == 4 && !memcmp(buf, "ping", 4));
    CHECK(send(peer, "pong", 4, 0) == 4);
    CHECK(trilogy_sock_wait_read(client) == TRILOGY_OK);
    CHECK(trilogy_sock_read(client, buf, 4) == 4 && !memcmp(buf, "pong", 4));
    CHECK(closesocket(peer) == 0);
    CHECK(trilogy_sock_wait_read(client) == TRILOGY_OK);
    CHECK(trilogy_sock_check(client) == TRILOGY_CLOSED_CONNECTION);
    CHECK(trilogy_sock_shutdown(client) == 0);
    CHECK(trilogy_sock_close(client) == 0);
    puts("PASS standalone Winsock, refused connect, timer, duplex I/O and close");
    return 0;
}
