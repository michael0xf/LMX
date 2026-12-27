#ifndef LMX_CHECK_PTY_H
#define LMX_CHECK_PTY_H
#include <poll.h>
#include <arpa/inet.h>
#include <netdb.h>
#include <sys/ioctl.h>
#include <sys/stat.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <sys/utsname.h>
#include <termios.h>

/* The POSIX headers declare struct tags. L2 names the types directly. */
typedef struct pollfd CheckEvent;
typedef struct winsize CheckSize;
typedef struct termios CheckModes;
typedef struct stat CheckStat;
typedef struct sockaddr CheckAddress;
typedef struct sockaddr_in CheckIPv4;
typedef struct sockaddr_in6 CheckIPv6;
typedef struct addrinfo CheckHost;
typedef struct sockaddr_un CheckLocalAddress;
typedef struct utsname CheckUname;
#ifdef __APPLE__
#define CHECK_PENDING PENDIN
#define CHECK_LANG "LC_ALL=en_US.UTF-8"
#else
#define CHECK_PENDING 0
#define CHECK_LANG "LC_ALL=C.UTF-8"
#endif
#endif
