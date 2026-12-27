/* Linux test. Each host worker borrows a different actor each round.
 * The barrier belongs to the test, and makes the ownership transfer explicit. */
#define _XOPEN_SOURCE 700
#include "lmx.h"
#include <assert.h>
#include <pthread.h>
#include <stdio.h>
#include <string.h>

enum { workers = 4, rounds = 12 };
static lmx_ctx *actors[workers];
static pthread_barrier_t next_round;

static void add(lmx_ctx *c, unsigned index, unsigned round)
{
    char request[256], wanted[64];
    const void *data;
    size_t size;
    lmx_val *reply, *packet, *expr, *result, *payload;
    int len = snprintf(request, sizeof request,
        "message:\n"
        "    id: \"actor-%u-round-%u\"\n"
        "    expression:\n"
        "        invoke:\n"
        "            method: \"tools/call\"\n"
        "            params:\n"
        "                name: \"post\"\n"
        "                arguments:\n"
        "                    value: %u\n", index, round, index + 1);
    assert(len > 0 && (size_t)len < sizeof request);
    reply = lmx_message(c, request, (size_t)len);
    assert(reply);
    packet = lmx_get(reply, "message");
    expr = lmx_get(packet, "expression");
    result = lmx_get(expr, "result");
    payload = lmx_get(result, "json");
    assert(payload && lmx_view(payload, &data, &size) == LMX_OK);
    snprintf(wanted, sizeof wanted, "{\"result\":%u}", (index + 1) * round);
    assert(size == strlen(wanted) && !memcmp(wanted, data, size));
    lmx_release(payload);
    lmx_release(result);
    lmx_release(expr);
    lmx_release(packet);
    lmx_release(reply);
}

static void *run(void *arg)
{
    unsigned worker = *(unsigned *)arg;
    unsigned round;
    for (round = 1; round <= rounds; ++round) {
        unsigned index = (worker + round - 1) % workers;
        int rc = pthread_barrier_wait(&next_round);
        assert(rc == 0 || rc == PTHREAD_BARRIER_SERIAL_THREAD);
        add(actors[index], index, round);
    }
    return NULL;
}

int main(void)
{
    pthread_t team[workers];
    unsigned id[workers], i;
    assert(!pthread_barrier_init(&next_round, NULL, workers));
    for (i = 0; i < workers; ++i) {
        id[i] = i;
        actors[i] = lmx_open(LMX_ABI_1);
        assert(actors[i]);
    }
    for (i = 0; i < workers; ++i)
        assert(!pthread_create(&team[i], NULL, run, &id[i]));
    for (i = 0; i < workers; ++i) assert(!pthread_join(team[i], NULL));
    for (i = 0; i < workers; ++i) assert(lmx_close(actors[i]) == LMX_OK);
    assert(!pthread_barrier_destroy(&next_round));
    puts("PASS: four peer actors, four host threads, 48 turns with rotating callers");
    return 0;
}
