#include "common.h"
#include "hiredis.h"

int main(void)
{
    redisReader *r = redisReaderCreate();
    const char wire[] = "*2\r\n$3\r\nLMX\r\n:198\r\n";
    void *ptr = NULL;
    CHECK(r && !redisReaderFeed(r, wire, sizeof wire - 1) && !redisReaderGetReply(r, &ptr) && ptr);
    redisReply *reply = ptr;
    CHECK(reply->type == REDIS_REPLY_ARRAY && reply->elements == 2 &&
          reply->element[0]->type == REDIS_REPLY_STRING &&
          reply->element[1]->type == REDIS_REPLY_INTEGER);
    printf("%s %d", reply->element[0]->str, (int)reply->element[1]->integer);
    freeReplyObject(reply);
    redisReaderFree(r);
    return 0;
}
