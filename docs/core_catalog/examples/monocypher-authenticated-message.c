#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "monocypher.h"
int main(void) {
    uint8_t key[32], nonce[24], header[4]={1,0,2,0};
    const uint8_t message[]="launch at dawn";
    uint8_t ciphertext[14], restored[14], tag[16]; size_t i;
    for(i=0;i<sizeof key;++i) key[i]=(uint8_t)i;
    for(i=0;i<sizeof nonce;++i) nonce[i]=(uint8_t)(80+i);
    crypto_aead_lock(ciphertext,tag,key,nonce,header,sizeof header,message,14);
    assert(crypto_aead_unlock(restored,tag,key,nonce,header,sizeof header,ciphertext,14)==0);
    assert(memcmp(restored,message,14)==0);
    ciphertext[0]^=1;
    assert(crypto_aead_unlock(restored,tag,key,nonce,header,sizeof header,ciphertext,14)!=0);
    ciphertext[0]^=1; header[0]^=1;
    assert(crypto_aead_unlock(restored,tag,key,nonce,header,sizeof header,ciphertext,14)!=0);
    crypto_wipe(key,sizeof key); crypto_wipe(restored,sizeof restored);
    puts("monocypher-authenticated-message: ok"); return 0;
}
