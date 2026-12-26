#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>
#include <stdlib.h>
#include "dyad.h"

static void on_panic(const char *msg) {
  fprintf(stderr, "probe: dyad panic: %s\n", msg);
  _exit(4);
}

int main(void) {
  int fd = -1; /* descriptors 0..1023 are inherited from fdfill (not instrumented) */
  fprintf(stderr, "probe: start\n");
  dyad_init();
  fprintf(stderr, "probe: step init done\n");
  dyad_atPanic(on_panic);
  dyad_Stream *server = dyad_newStream();
  if (dyad_listen(server, 47123) != 0) { fprintf(stderr, "probe: listen failed\n"); return 3; }
  fprintf(stderr, "probe: listening socket = %d\n", (int) dyad_getSocket(server));
  fprintf(stderr, "probe: calling dyad_update\n");
  dyad_update();
  fprintf(stderr, "probe: dyad_update returned\n");
  dyad_shutdown();
  return 0;
}
