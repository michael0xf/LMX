#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "hiredis.h"

int main(void)
{
    redisReader *reader = redisReaderCreate();
    void *decoded = NULL;
    redisReply *reply;
    assert(reader != NULL);
    assert(redisReaderFeed(reader, "*2\r\n$4\r\nname\r\n:4", 16) == REDIS_OK);
    assert(redisReaderGetReply(reader, &decoded) == REDIS_OK && decoded == NULL);
    assert(redisReaderFeed(reader, "2\r\n", 3) == REDIS_OK);
    assert(redisReaderGetReply(reader, &decoded) == REDIS_OK && decoded != NULL);
    reply = decoded;
    assert(reply->type == REDIS_REPLY_ARRAY && reply->elements == 2);
    assert(reply->element[0]->type == REDIS_REPLY_STRING && strcmp(reply->element[0]->str, "name") == 0);
    assert(reply->element[1]->type == REDIS_REPLY_INTEGER && reply->element[1]->integer == 42);
    freeReplyObject(reply);
    redisReaderFree(reader);
    puts("RESP reply: name, 42");
    return 0;
}
