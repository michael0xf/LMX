#ifndef LMX_COMMANDER_PORT_API_H
#define LMX_COMMANDER_PORT_API_H
/* L2 216 spells c.X as X, except for c.timespec and c.dirent.
   Linux declares these four records only as struct tags. */
#include <sys/stat.h>
#include <poll.h>
#include <sys/socket.h>
#include <sys/un.h>
typedef struct stat NcApiStat;
typedef struct pollfd NcApiPoll;
typedef struct sockaddr_un NcApiAddress;
typedef struct ucred NcApiPeer;
#endif
