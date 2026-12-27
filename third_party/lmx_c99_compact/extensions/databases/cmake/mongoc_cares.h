/* SPDX-License-Identifier: MIT
 * Included only by the private mongoc-client.c build view. libmongoc keeps
 * ownership of the seed list, URI validation and polling schedule. */
#include <ares.h>
#include <pthread.h>

typedef struct {
   const char *name;
   ares_dns_rec_type_t type;
   mongoc_rr_data_t *data;
   bson_error_t *error;
   ares_status_t status;
   bool valid;
} lmx_cares_query;

static pthread_once_t lmx_cares_once = PTHREAD_ONCE_INIT;
static int lmx_cares_init_status = ARES_ENOTINITIALIZED;

static void
lmx_cares_init(void)
{
   lmx_cares_init_status = ares_library_init(ARES_LIB_INIT_ALL);
}

static void
lmx_cares_answer(void *arg, ares_status_t status, size_t timeouts, const ares_dns_record_t *answer)
{
   lmx_cares_query *q = arg;
   BSON_UNUSED(timeouts);
   q->status = status;
   if (status != ARES_SUCCESS || !answer) {
      return;
   }

   const size_t count = ares_dns_record_rr_cnt(answer, ARES_SECTION_ANSWER);
   uint32_t matches = 0;
   for (size_t i = 0; i < count; ++i) {
      const ares_dns_rr_t *rr = ares_dns_record_rr_get_const(answer, ARES_SECTION_ANSWER, i);
      if (ares_dns_rr_get_type(rr) != q->type || ares_dns_rr_get_class(rr) != ARES_CLASS_IN) {
         continue;
      }
      if (q->type == ARES_REC_TYPE_SRV) {
         mongoc_host_list_t host;
         const char *target = ares_dns_rr_get_str(rr, ARES_RR_SRV_TARGET);
         uint16_t port = ares_dns_rr_get_u16(rr, ARES_RR_SRV_PORT);
         if (!target || !*target || !port) {
            q->status = ARES_EBADRESP;
            return;
         }
         if (!_mongoc_host_list_from_hostport_with_err(&host, mstr_cstring(target), port, q->error)) {
            return;
         }
         _mongoc_host_list_upsert(&q->data->hosts, &host);
         uint32_t ttl = ares_dns_rr_get_ttl(rr);
         if (!matches || ttl < q->data->min_ttl) {
            q->data->min_ttl = ttl;
         }
      } else {
         /* One TXT record may contain multiple length-prefixed strings.
          * c-ares combines them. Preserve libmongoc's 255-byte wire limit. */
         size_t length = 0;
         size_t chunks = ares_dns_rr_get_abin_cnt(rr, ARES_RR_TXT_DATA);
         const unsigned char *text = ares_dns_rr_get_bin(rr, ARES_RR_TXT_DATA, &length);
         if (matches || !chunks || !text || length + chunks > 255 || memchr(text, 0, length)) {
            _mongoc_set_error(q->error, MONGOC_ERROR_STREAM, MONGOC_ERROR_STREAM_NAME_RESOLUTION,
                              "%s TXT record for \"%s\"", matches ? "Multiple" : "Invalid", q->name);
            return;
         }
         q->data->txt_record_opts = bson_strndup((const char *)text, length);
      }
      ++matches;
   }
   if (q->type == ARES_REC_TYPE_SRV) {
      q->data->count = matches;
   }
   q->status = matches ? ARES_SUCCESS : ARES_ENODATA;
   q->valid = matches != 0;
}

static bool
lmx_cares_lookup(const char *name, mongoc_rr_type_t type, mongoc_rr_data_t *data, bool tcp, bson_error_t *error)
{
   lmx_cares_query q = {name, type == MONGOC_RR_SRV ? ARES_REC_TYPE_SRV : ARES_REC_TYPE_TXT,
                        data, error, ARES_ENODATA, false};
   ares_channel_t *channel = NULL;
   ares_dns_record_t *request = NULL;
   struct ares_options opts = {0};
   opts.flags = ARES_FLAG_USEVC;
   pthread_once(&lmx_cares_once, lmx_cares_init);
   int rc = lmx_cares_init_status;
   if (rc == ARES_SUCCESS) {
      rc = ares_init_options(&channel, &opts, ARES_OPT_EVENT_THREAD | (tcp ? ARES_OPT_FLAGS : 0));
   }
   if (rc == ARES_SUCCESS) {
      rc = ares_dns_record_create(&request, 0, ARES_FLAG_RD, ARES_OPCODE_QUERY, ARES_RCODE_NOERROR);
   }
   if (rc == ARES_SUCCESS) {
      rc = ares_dns_record_query_add(request, name, q.type, ARES_CLASS_IN);
   }
   if (rc == ARES_SUCCESS) {
      rc = ares_search_dnsrec(channel, request, lmx_cares_answer, &q);
   }
   if (rc == ARES_SUCCESS) {
      /* c-ares owns retries, timeouts and UDP to TCP fallback. Join before
       * returning the response fields owned by the caller. */
      rc = ares_queue_wait_empty(channel, -1);
   }
   ares_dns_record_destroy(request);
   if (channel) {
      ares_destroy(channel);
   }
   if (rc == ARES_SUCCESS) {
      rc = q.status;
   }
   if (rc != ARES_SUCCESS) {
      _mongoc_set_error(error, MONGOC_ERROR_STREAM, MONGOC_ERROR_STREAM_NAME_RESOLUTION,
                        "c-ares SRV/TXT lookup for \"%s\": %s", name, ares_strerror(rc));
      /* MongoDB ignores failures fetching optional TXT settings. */
      return type == MONGOC_RR_TXT && rc != ARES_EBADRESP;
   }
   return q.valid;
}
