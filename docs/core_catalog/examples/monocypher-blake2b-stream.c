#include <assert.h>
#include <stdio.h>
#include "monocypher.h"
int main(void) {
    const uint8_t message[]={97,98,99};
    const uint8_t expected[32]={0xbd,0xdd,0x81,0x3c,0x63,0x42,0x39,0x72,0x31,0x71,0xef,0x3f,0xee,0x98,0x57,0x9b,0x94,0x96,0x4e,0x3b,0xb1,0xcb,0x3e,0x42,0x72,0x62,0xc8,0xc0,0x68,0xd5,0x23,0x19};
    uint8_t direct[32], streamed[32]; crypto_blake2b_ctx state;
    crypto_blake2b(direct,sizeof direct,message,sizeof message);
    crypto_blake2b_init(&state,sizeof streamed);
    crypto_blake2b_update(&state,message,1);
    crypto_blake2b_update(&state,message+1,2);
    crypto_blake2b_final(&state,streamed);
    assert(crypto_verify32(direct,expected)==0);
    assert(crypto_verify32(streamed,expected)==0);
    puts("monocypher-blake2b-stream: ok"); return 0;
}
