#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>
/* not instrumented: fills descriptors 0..1023 and execs the probe, which inherits them */
int main(int argc, char **argv) {
  int fd;
  if (argc < 2) return 1;
  do { fd = open("/dev/null", O_RDONLY); if (fd < 0) { perror("open"); return 2; } } while (fd < 1022);
  execv(argv[1], argv + 1);
  perror("execv");
  return 3;
}
