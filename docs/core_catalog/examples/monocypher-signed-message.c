#include <assert.h>
#include <stdio.h>
#include "monocypher.h"
int main(void) {
    uint8_t seed[32],secret[64],public_key[32],signature[64],message[]={112,97,121,58};
    size_t i; for(i=0;i<32;++i) seed[i]=(uint8_t)(i+7);
    crypto_eddsa_key_pair(secret,public_key,seed);
    crypto_eddsa_sign(signature,secret,message,sizeof message);
    assert(crypto_eddsa_check(signature,public_key,message,sizeof message)==0);
    message[0]^=1;
    assert(crypto_eddsa_check(signature,public_key,message,sizeof message)!=0);
    message[0]^=1; signature[12]^=1;
    assert(crypto_eddsa_check(signature,public_key,message,sizeof message)!=0);
    crypto_wipe(secret,sizeof secret); crypto_wipe(seed,sizeof seed);
    puts("monocypher-signed-message: ok"); return 0;
}
