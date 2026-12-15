#include <assert.h>
#include <stdio.h>
#include "libssh2.h"
#include <string.h>

int main(void) {
    const char key[] = "AAAAC3NzaC1lZDI1NTE5AAAAIAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8g";
    const char line[] = "example.test ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8g";
    assert(libssh2_init(0) == 0);
    LIBSSH2_SESSION *session = libssh2_session_init();
    assert(session);
    LIBSSH2_KNOWNHOSTS *hosts = libssh2_knownhost_init(session);
    assert(hosts);
    assert(libssh2_knownhost_readline(hosts, line, strlen(line), LIBSSH2_KNOWNHOST_FILE_OPENSSH) == 0);
    int flags = LIBSSH2_KNOWNHOST_TYPE_PLAIN | LIBSSH2_KNOWNHOST_KEYENC_BASE64 | LIBSSH2_KNOWNHOST_KEY_ED25519;
    assert(libssh2_knownhost_check(hosts, "example.test", key, strlen(key), flags, NULL) == LIBSSH2_KNOWNHOST_CHECK_MATCH);
    assert(libssh2_knownhost_check(hosts, "other.test", key, strlen(key), flags, NULL) == LIBSSH2_KNOWNHOST_CHECK_NOTFOUND);
    libssh2_knownhost_free(hosts);
    assert(libssh2_session_free(session) == 0);
    libssh2_exit();
    puts("known_hosts: example.test matches; other.test absent");
    return 0;
}
