#include <assert.h>
#include <stdio.h>
#include "sodium.h"

int main(void) {
    unsigned char key[crypto_auth_hmacsha256_KEYBYTES], tag[crypto_auth_hmacsha256_BYTES];
    unsigned char message[] = "amount=10";
    assert(sodium_init() >= 0);
    for (unsigned int i = 0; i < sizeof(key); ++i) key[i] = (unsigned char)i;
    assert(crypto_auth_hmacsha256(tag, message, 9, key) == 0);
    assert(crypto_auth_hmacsha256_verify(tag, message, 9, key) == 0);
    message[8] = '9';
    assert(crypto_auth_hmacsha256_verify(tag, message, 9, key) != 0);
    sodium_memzero(key, sizeof(key));
    for (unsigned int i = 0; i < sizeof(key); ++i) assert(key[i] == 0);
    puts("HMAC: original accepted, changed amount rejected");
    return 0;
}
