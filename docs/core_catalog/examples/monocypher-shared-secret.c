#include <assert.h>
#include <stdio.h>
#include "monocypher.h"
int main(void) {
    uint8_t alice[32],bob[32],alice_public[32],bob_public[32];
    uint8_t left[32],right[32],left_key[32],right_key[32],zero[32]={0}; size_t i;
    for(i=0;i<32;++i) { alice[i]=(uint8_t)(i+1); bob[i]=(uint8_t)(64-i); }
    crypto_x25519_public_key(alice_public,alice); crypto_x25519_public_key(bob_public,bob);
    crypto_x25519(left,alice,bob_public); crypto_x25519(right,bob,alice_public);
    assert(crypto_verify32(left,right)==0 && crypto_verify32(left,zero)!=0);
    crypto_blake2b(left_key,32,left,32); crypto_blake2b(right_key,32,right,32);
    assert(crypto_verify32(left_key,right_key)==0);
    crypto_wipe(alice,32); crypto_wipe(bob,32); crypto_wipe(left,32); crypto_wipe(right,32);
    crypto_wipe(left_key,32); crypto_wipe(right_key,32);
    assert(crypto_verify32(alice,zero)==0);
    puts("monocypher-shared-secret: ok"); return 0;
}
