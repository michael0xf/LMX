/* Device-independent operations exercised in a real FreeDOS guest. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <kiss_fftr.h>
#include <sched.h>
#include <port_xlsx.h>
#include <qrcodegen.h>
#include <quirc.h>
#include <geodesic.h>
#include <xxhash.h>
#include <cJSON.h>
#include <miniz.h>
#include <decNumber.h>
#include <vterm.h>
#include <audio_edit/port_audio_edit_api.h>
#include <photo/port_photo_job.h>
#include <pdf/port_pdf_api.h>

#define CHECK(x) do { if (!(x)) { printf("line %d: %s\n", __LINE__, #x); return 1; } } while (0)

unsigned _stklen = 2U * 1024 * 1024;
static unsigned char document[65536];
static size_t used;
static int sink(void *ctx, const void *data, size_t bytes)
{
    (void)ctx;
    if (bytes > sizeof document - used) return 0;
    memcpy(document + used, data, bytes);
    used += bytes;
    return 1;
}

static int image(void)
{
    unsigned a[64], b[64];
    for (int i = 0; i < 64; ++i) { a[i] = 0xff00ffff; b[i] = 0xffff0000; }
    unsigned *frames[] = {a, b};
    int delays[] = {7, 31}, *times, width, height;
    unsigned char *gif;
    int n = nc_gif_write(frames, delays, 2, 8, 8, &gif);
    CHECK(n > 0);
    unsigned **read;
    CHECK(nc_gif_read(gif, n, &width, &height, &read, &times) == 2);
    CHECK(width == 8 && height == 8 && times[0] == 7 && times[1] == 31);
    CHECK(read[0][0] != read[1][0]);
    free(read[0]); free(read[1]); free(read); free(times);
    nc_image_release(gif);
    unsigned *pixels;
    unsigned char *webp;
    n = nc_image_encode(".webp", a, 8, 8, &webp);
    CHECK(n > 0 && nc_image_decode(webp, n, &pixels, &width, &height));
    CHECK(width == 8 && height == 8 && !memcmp(pixels, a, sizeof a));
    nc_image_release(webp);
    nc_image_free(pixels);
    puts("GIF frames, delays and WebP PASS");
    return 0;
}

static int photo_pdf(void)
{
    unsigned pixels[64];
    for (int i = 0; i < 64; ++i) pixels[i] = 0xff00ffff;
    unsigned char *png = NULL;
    int n = nc_image_encode(".png", pixels, 8, 8, &png);
    CHECK(n > 0);
    NcPdfInput *source = nc_pdf_inspect(png, n);
    CHECK(source && nc_pdf_count(source) == 1 && nc_pdf_kind(source) == 2);
    NcPdfOutput *pdf = nc_pdf_create(sink, NULL);
    CHECK(pdf && nc_pdf_append(pdf, source, 1, 0, 0, 0, 0xffffff));
    CHECK(nc_pdf_seal(pdf) && nc_pdf_verify(pdf, document, used));
    nc_pdf_destroy(pdf);
    nc_pdf_dispose(source);
    NcPhotoJob *job = nc_ph_start(png, n, 4, 2);
    CHECK(job);
    while (!nc_ph_ready(job)) sched_yield();
    NcPhoto *jpg = nc_ph_take(job);
    CHECK(jpg && jpg->width == 4 && jpg->height == 4 && jpg->size > 2);
    CHECK(jpg->data[0] == 0xff && jpg->data[1] == 0xd8);
    nc_photo_free(jpg);
    puts("PNG to PDF, verify, JPEG worker PASS");
    return 0;
}

static int sheet(void)
{
    xlsxiowriter w = xlsxiowrite_open("check.xlsx", "Data");
    CHECK(w);
    xlsxiowrite_add_cell_string(w, "LMX");
    xlsxiowrite_add_cell_int(w, 233);
    xlsxiowrite_next_row(w);
    CHECK(!xlsxiowrite_close(w));
    xlsxioreader reader = xlsxioread_open("check.xlsx");
    CHECK(reader);
    xlsxioreadersheet s = xlsxioread_sheet_open(reader, "Data", XLSXIOREAD_SKIP_NONE);
    CHECK(s && xlsxioread_sheet_next_row(s));
    int flags = 0;
    char *text = nc_xlsx_cell(s, &flags);
    CHECK(text && strcmp(text, "LMX") == 0);
    free(text);
    text = nc_xlsx_cell(s, &flags);
    CHECK(text && strcmp(text, "233") == 0);
    free(text);
    xlsxioread_sheet_close(s);
    xlsxioread_close(reader);
    mz_zip_archive zip = {0};
    CHECK(mz_zip_reader_init_file(&zip, "check.xlsx", 0));
    CHECK(mz_zip_reader_get_num_files(&zip) > 1);
    CHECK(mz_zip_reader_end(&zip));
    puts("XLSX write and read, ZIP PASS");
    return 0;
}

static int media(void)
{
    float samples[32] = {0, .5f, -.5f};
    FILE *wav = fopen("wave.wav", "w+b");
    CHECK(wav);
    NcAuCodec *w = nc_au_encoder(wav, 8000, 1, 32);
    CHECK(w && nc_au_feed(w, samples, 32, 1.0) && nc_au_seal(w));
    nc_au_release(w);
    rewind(wav);
    NcAuPcm pcm = { .budget = 256 }, stereo = { .budget = 256 };
    CHECK(nc_au_decode(wav, &pcm) && pcm.frames == 32 && pcm.channels == 1);
    CHECK(pcm.samples[1] == .5f && pcm.samples[2] == -.5f);
    CHECK(nc_au_convert(&stereo, pcm.samples, 32, 8000, 1, 16000, 2));
    CHECK(stereo.frames == 64 && stereo.channels == 2);
    free(pcm.samples);
    free(stereo.samples);
    fclose(wav);
    double impulse[16] = {1};
    kiss_fft_cpx spectrum[9];
    kiss_fftr_cfg cfg = kiss_fftr_alloc(16, 0, NULL, NULL);
    CHECK(cfg);
    kiss_fftr(cfg, impulse, spectrum);
    kiss_fftr_free(cfg);
    for (int i = 0; i < 9; ++i)
        CHECK(fabs(spectrum[i].r - 1) < 1e-9 && fabs(spectrum[i].i) < 1e-9);
    puts("WAVE encode, decode, resample, FFT PASS");
    return 0;
}

int main(void)
{
    unsigned value = 1, expected = 1;
    uint64_t wide = UINT64_C(0x100000001), old = 1;
    CHECK(__atomic_compare_exchange_n(&value, &expected, 2, 0, __ATOMIC_ACQ_REL, __ATOMIC_ACQUIRE));
    CHECK(value == 2 && expected == 1);
    CHECK(!__atomic_compare_exchange_n(&wide, &old, 3, 0, __ATOMIC_ACQ_REL, __ATOMIC_ACQUIRE));
    CHECK(old == wide && wide == UINT64_C(0x100000001));
    CHECK(__atomic_compare_exchange_n(&wide, &old, 3, 0, __ATOMIC_ACQ_REL, __ATOMIC_ACQUIRE));
    CHECK(wide == 3 && old == UINT64_C(0x100000001));
    puts("386 atomic compare-exchange PASS");
    struct geod_geodesic world;
    double metres;
    geod_init(&world, 6378137, 1 / 298.257223563);
    geod_inverse(&world, 0, 0, 0, 1, &metres, NULL, NULL);
    CHECK(fabs(metres - 111319.49079327) < .01);
    uint8_t tmp[qrcodegen_BUFFER_LEN_MAX], qr[qrcodegen_BUFFER_LEN_MAX];
    CHECK(qrcodegen_encodeText("LMX", tmp, qr, qrcodegen_Ecc_LOW, 1, 40, qrcodegen_Mask_AUTO, true));
    CHECK(qrcodegen_getSize(qr) == 21);
    struct quirc *scanner = quirc_new();
    enum { side = (21 + 8) * 4 };
    CHECK(scanner && quirc_resize(scanner, side, side) == 0);
    uint8_t *bitmap = quirc_begin(scanner, NULL, NULL);
    CHECK(bitmap);
    for (int y = 0; y < side; ++y)
        for (int x = 0; x < side; ++x)
            bitmap[side * y + x] = qrcodegen_getModule(qr, x / 4 - 4, y / 4 - 4) ? 0 : 255;
    quirc_end(scanner);
    CHECK(quirc_count(scanner) == 1);
    struct quirc_code code;
    struct quirc_data data;
    quirc_extract(scanner, 0, &code);
    CHECK(quirc_decode(&code, &data) == QUIRC_SUCCESS);
    CHECK(data.payload_len == 3 && !memcmp(data.payload, "LMX", 3));
    quirc_destroy(scanner);
    CHECK(XXH64("", 0, 0) == 0xef46db3751d8e999ULL);
    cJSON *j = cJSON_Parse("[233]");
    CHECK(j && cJSON_GetArrayItem(j, 0)->valueint == 233);
    cJSON_Delete(j);
    VTerm *term = vterm_new(25, 80);
    CHECK(term && vterm_input_write(term, "LMX", 3) == 3);
    vterm_free(term);
    decNumber a, sum;
    decContext ctx;
    decContextDefault(&ctx, DEC_INIT_DECIMAL128);
    decNumberFromInt32(&a, 2);
    decNumberAdd(&sum, &a, &a, &ctx);
    CHECK(decNumberToInt32(&sum, &ctx) == 4);
    puts("GPS, QR, XXH64, JSON, vterm, decimal PASS");
    if (sheet() || media() || image() || photo_pdf()) return 1;
    puts("LMX DOS libraries PASS");
    return 0;
}
