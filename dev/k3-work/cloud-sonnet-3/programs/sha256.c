/* sha256.c (cloud-sonnet-3): the pair of sha256.lm2 */
#include <stdint.h>
#include <stdio.h>

static void constants(uint32_t *k)
{
    static const uint32_t values[64] = {1116352408U, 1899447441U, 3049323471U, 3921009573U, 961987163U, 1508970993U, 2453635748U, 2870763221U, 3624381080U, 310598401U, 607225278U, 1426881987U, 1925078388U, 2162078206U, 2614888103U, 3248222580U, 3835390401U, 4022224774U, 264347078U, 604807628U, 770255983U, 1249150122U, 1555081692U, 1996064986U, 2554220882U, 2821834349U, 2952996808U, 3210313671U, 3336571891U, 3584528711U, 113926993U, 338241895U, 666307205U, 773529912U, 1294757372U, 1396182291U, 1695183700U, 1986661051U, 2177026350U, 2456956037U, 2730485921U, 2820302411U, 3259730800U, 3345764771U, 3516065817U, 3600352804U, 4094571909U, 275423344U, 430227734U, 506948616U, 659060556U, 883997877U, 958139571U, 1322822218U, 1537002063U, 1747873779U, 1955562222U, 2024104815U, 2227730452U, 2361852424U, 2428436474U, 2756734187U, 3204031479U, 3329325298U};
    for (size_t i = 0; i < 64; i++)
        k[i] = values[i];
}

static void block(uint32_t *h, const uint32_t *k, const uint8_t *data, size_t at)
{
    uint32_t w[64];
    size_t t = 0;
    for (; t < 16; t++)
        w[t] = ((uint32_t)data[at + 4 * t] << 24) | ((uint32_t)data[at + 4 * t + 1] << 16) | ((uint32_t)data[at + 4 * t + 2] << 8) | (uint32_t)data[at + 4 * t + 3];
    for (; t < 64; t++) {
        uint32_t x = w[t - 15], y = w[t - 2];
        uint32_t s0 = ((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3);
        uint32_t s1 = ((y >> 17) | (y << 15)) ^ ((y >> 19) | (y << 13)) ^ (y >> 10);
        w[t] = w[t - 16] + s0 + w[t - 7] + s1;
    }
    uint32_t a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], z = h[7];
    for (t = 0; t < 64; t++) {
        uint32_t big1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7));
        uint32_t ch = (e & f) ^ ((e ^ 4294967295U) & g);
        uint32_t t1 = z + big1 + ch + k[t] + w[t];
        uint32_t big0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10));
        uint32_t maj = (a & b) ^ (a & c) ^ (b & c);
        uint32_t t2 = big0 + maj;
        z = g;
        g = f;
        f = e;
        e = d + t1;
        d = c;
        c = b;
        b = a;
        a = t1 + t2;
    }
    h[0] += a;
    h[1] += b;
    h[2] += c;
    h[3] += d;
    h[4] += e;
    h[5] += f;
    h[6] += g;
    h[7] += z;
}

int main(void)
{
    static uint32_t k[64], h[8];
    static uint8_t data[1000064];
    constants(k);
    uint32_t seed = 1U;
    for (size_t i = 0; i < 1000000; i++) {
        seed = seed * 1103515245U + 12345U;
        data[i] = (uint8_t)(seed >> 16);
    }
    data[1000000] = 128U;
    uint32_t bits = 8000000U;
    data[1000060] = (uint8_t)(bits >> 24);
    data[1000061] = (uint8_t)(bits >> 16);
    data[1000062] = (uint8_t)(bits >> 8);
    data[1000063] = (uint8_t)bits;
    for (int round = 0; round < 220; round++) {
        h[0] = 1779033703U;
        h[1] = 3144134277U;
        h[2] = 1013904242U;
        h[3] = 2773480762U;
        h[4] = 1359893119U;
        h[5] = 2600822924U;
        h[6] = 528734635U;
        h[7] = 1541459225U;
        for (size_t at = 0; at < 1000064; at += 64)
            block(h, k, data, at);
        data[(size_t)round] = (uint8_t)h[0];
    }
    printf("%08x%08x%08x%08x\n", h[0], h[1], h[2], h[3]);
    return 0;
}
