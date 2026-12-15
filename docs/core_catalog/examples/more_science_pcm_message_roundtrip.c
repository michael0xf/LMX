#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "quiet.h"
#include "more_science_quiet_profile.h"

int main(void)
{
    const char *profile=more_science_quiet_profile;
    quiet_encoder_options *eo=quiet_encoder_profile_str(profile,"audible");
    quiet_decoder_options *do_=quiet_decoder_profile_str(profile,"audible");
    assert(eo && do_);
    quiet_encoder *encoder=quiet_encoder_create(eo,44100);
    quiet_decoder *decoder=quiet_decoder_create(do_,44100);
    assert(encoder && decoder);
    quiet_decoder_set_nonblocking(decoder);
    assert(quiet_encoder_send(encoder,"LMX",3)==3);
    quiet_encoder_close(encoder);
    quiet_sample_t samples[1024];
    int blocks=0;
    for (;;) {
        ssize_t count=quiet_encoder_emit(encoder,samples,1024);
        assert(count>=0 && ++blocks<1000);
        if(count==0) break;
        assert(quiet_decoder_consume(decoder,samples,(size_t)count)==count);
    }
    for(size_t sample=0;sample<1024;++sample) samples[sample]=0.0f;
    for(int i=0;i<4;++i) assert(quiet_decoder_consume(decoder,samples,1024)==1024);
    quiet_decoder_flush(decoder);
    uint8_t message[16];
    assert(quiet_decoder_recv(decoder,message,sizeof message)==3);
    assert(memcmp(message,"LMX",3)==0);
    quiet_decoder_destroy(decoder);quiet_encoder_destroy(encoder);
    free(do_);free(eo);
    puts("PCM modem round trip = LMX (3 bytes)");
    return 0;
}
