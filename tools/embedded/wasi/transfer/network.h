#pragma once
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netdb.h>
#include <netinet/tcp.h>
#include <sys/select.h>
#include <sys/socket.h>
#include <sys/uio.h>
#include <unistd.h>
#define SO_REUSEADDR 2
#define SO_ERROR 4
#define SO_KEEPALIVE 9
#define SO_SNDBUF 7
#define SO_RCVBUF 8
#define MSG_NOSIGNAL 0
#define RECV_TYPE_ARG1 int
#define RECV_TYPE_ARG2 void *
#define RECV_TYPE_ARG3 size_t
#define RECV_TYPE_ARG4 int
#define RECV_TYPE_RETV ssize_t
#define SEND_TYPE_ARG1 int
#define SEND_TYPE_ARG2 void *
#define SEND_TYPE_ARG3 size_t
#define SEND_TYPE_ARG4 int
#define SEND_QUAL_ARG2 const
#define SEND_TYPE_RETV ssize_t
int closesocket(int fd);
#define SOL_IP IPPROTO_IP
#define HAVE_SOCKET 1
#define HAVE_FCNTL_O_NONBLOCK 1
#define CURL_OS "wasm32-wasi"
int wt_socket(int domain,int type,int protocol);
int wt_bind(int fd,const struct sockaddr *address,socklen_t size);
int wt_connect(int fd,const struct sockaddr *address,socklen_t size);
int wt_getname(int fd,struct sockaddr *address,socklen_t *size,int remote);
int wt_setsockopt(int fd,int level,int key,const void *value,socklen_t size);
int wt_getsockopt(int fd,int level,int key,void *value,socklen_t *size);
int wt_lookup(const char *host,const char *service,const struct addrinfo *hints,struct addrinfo **out);
int wt_select(int nfds,fd_set *rd,fd_set *wr,fd_set *ex,struct timeval *tv);
ssize_t wt_send(int fd,const void *data,size_t count,int flags);
ssize_t wt_recv(int fd,void *data,size_t count,int flags);
int wt_flags(int fd,int cmd,int flags);
#define socket(...) wt_socket(__VA_ARGS__)
#define getaddrinfo(...) wt_lookup(__VA_ARGS__)
#define freeaddrinfo(ptr) free(ptr)
#define bind(...) wt_bind(__VA_ARGS__)
#define connect(...) wt_connect(__VA_ARGS__)
#define getsockname(...) wt_getname(__VA_ARGS__,0)
#define getpeername(...) wt_getname(__VA_ARGS__,1)
#define getsockopt(...) wt_getsockopt(__VA_ARGS__)
#define setsockopt(...) wt_setsockopt(__VA_ARGS__)
#define select(...) wt_select(__VA_ARGS__)
#define recv(...) wt_recv(__VA_ARGS__)
#define send(...) wt_send(__VA_ARGS__)
#define fcntl(...) wt_flags(__VA_ARGS__)
