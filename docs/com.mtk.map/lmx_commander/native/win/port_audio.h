#ifndef NC_WIN_AUDIO
#define NC_WIN_AUDIO
#include <io.h>
/* miniaudio reads the original UTF-16-opened, checked file even if its
   directory entry changes while the device is streaming. */
typedef struct { ma_sound sound; ma_decoder decoder; int fd; } NcAudio;
static ma_result nc_audio_read(ma_decoder *d, void *buf, size_t size, size_t *taken) {
    NcAudio *p = d->pUserData;
    int n = _read(p->fd,buf,size > 0x40000000U ? 0x40000000U : (unsigned)size);
    if (taken) *taken = n > 0 ? (size_t)n : 0;
    if (n < 0) return MA_IO_ERROR;
    return n || !size ? MA_SUCCESS : MA_AT_END;
}
static ma_result nc_audio_seek(ma_decoder *d, ma_int64 pos, ma_seek_origin origin) {
    NcAudio *p = d->pUserData;
    return _lseeki64(p->fd,pos,origin == ma_seek_origin_start ? SEEK_SET :
                 origin == ma_seek_origin_current ? SEEK_CUR : SEEK_END) < 0 ? MA_BAD_SEEK : MA_SUCCESS;
}
static ma_result nc_audio_open(ma_engine *engine, int fd, int flags, ma_sound *sound) {
    NcAudio *p = (NcAudio *)sound;
    ma_result rc;
    p->fd=fd;
    rc=ma_decoder_init(nc_audio_read,nc_audio_seek,p,NULL,&p->decoder);
    if (rc!=MA_SUCCESS) return rc;
    rc=ma_sound_init_from_data_source(engine,&p->decoder,flags & ~MA_SOUND_FLAG_STREAM,NULL,sound);
    if (rc!=MA_SUCCESS) ma_decoder_uninit(&p->decoder);
    return rc;
}
static void nc_audio_close(ma_sound *sound) {
    ma_sound_uninit(sound);
    ma_decoder_uninit(&((NcAudio *)sound)->decoder);
}
#endif
