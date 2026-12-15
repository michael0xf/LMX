#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "miniz.h"
int main(void) {
    const char payload[]="mode=offline";
    mz_zip_archive writer, reader;
    void *zip_data=NULL; size_t zip_size=0; char restored[12];
    int writer_live=0, reader_live=0, result=1, index;
    memset(&writer,0,sizeof writer); memset(&reader,0,sizeof reader);
    if(!mz_zip_writer_init_heap(&writer,0,0)) goto done;
    writer_live=1;
    if(!mz_zip_writer_add_mem(&writer,"config.txt",payload,12,MZ_BEST_COMPRESSION)) goto done;
    if(!mz_zip_writer_finalize_heap_archive(&writer,&zip_data,&zip_size)) goto done;
    if(!mz_zip_writer_end(&writer)) { writer_live=0; goto done; }
    writer_live=0;
    if(!mz_zip_reader_init_mem(&reader,zip_data,zip_size,0)) goto done;
    reader_live=1;
    index=mz_zip_reader_locate_file(&reader,"config.txt",NULL,0);
    if(index<0 || !mz_zip_reader_extract_to_mem(&reader,(mz_uint)index,restored,sizeof restored,0)) goto done;
    assert(memcmp(restored,payload,12)==0);
    assert(mz_zip_reader_locate_file(&reader,"missing.txt",NULL,0)<0);
    result=0;
done:
    if(reader_live && !mz_zip_reader_end(&reader)) result=1;
    if(writer_live && !mz_zip_writer_end(&writer)) result=1;
    mz_free(zip_data);
    if(result) return result;
    puts("miniz-memory-zip: ok"); return 0;
}
