# postgresql-libpq

[All operator groups](../operators.en.md) · [SQL](db-sql.en.md)

Group: `db\sql`.

<a id="library-postgresql-postgresql-libpq"></a>
## postgresql-libpq

PostgreSQL's C client includes encoding helpers usable without a database connection.

[Library help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) · [Operation catalog](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx)

### Example

Measure the UTF-8 byte length of the euro sign at the start of an admitted string.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_postgresql_postgresql_libpq\capi_167abcbd36f69441(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_s` | A readable NUL-terminated UTF-8 string beginning with bytes E2 82 AC for U+20AC. |
| `arg_encoding` | `6` — The pinned PostgreSQL encoding identifier PG\_UTF8. |

Conditions of this example:

- Supply a valid complete UTF-8 character. PQmblen is a length helper, not a complete string validator.
- The helper borrows the input string and retains no pointer.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `postgresql/src/interfaces/libpq/libpq-events.h`

| Operation | Reference and C signature |
| --- | --- |
| [`db\sql\PQfireResultCreateEvents`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L88) | `extern int PQfireResultCreateEvents ( PGconn * conn , PGresult * res )` |
| [`db\sql\PQinstanceData`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L79) | `extern void * PQinstanceData ( const PGconn * conn , PGEventProc proc )` |
| [`db\sql\PQregisterEventProc`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L72) | `extern int PQregisterEventProc ( PGconn * conn , PGEventProc proc , const char * name , void * passThrough )` |
| [`db\sql\PQresultInstanceData`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L85) | `extern void * PQresultInstanceData ( const PGresult * result , PGEventProc proc )` |
| [`db\sql\PQresultSetInstanceData`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L82) | `extern int PQresultSetInstanceData ( PGresult * result , PGEventProc proc , void * data )` |
| [`db\sql\PQsetInstanceData`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L76) | `extern int PQsetInstanceData ( PGconn * conn , PGEventProc proc , void * data )` |

#### `postgresql/src/interfaces/libpq/libpq-fe.h`

| Operation | Reference and C signature |
| --- | --- |
| [`db\sql\PQbackendPID`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L416) | `extern int PQbackendPID ( const PGconn * conn )` |
| [`db\sql\PQbinaryTuples`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L591) | `extern int PQbinaryTuples ( const PGresult * res )` |
| [`db\sql\PQcancel`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L393) | `extern int PQcancel ( PGcancel * cancel , char * errbuf , int errbufsize )` |
| [`db\sql\PQcancelBlocking`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L375) | `extern int PQcancelBlocking ( PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelCreate`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L369) | `extern PGcancelConn * PQcancelCreate ( PGconn * conn )` |
| [`db\sql\PQcancelErrorMessage`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L381) | `extern char * PQcancelErrorMessage ( const PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelFinish`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L383) | `extern void PQcancelFinish ( PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelPoll`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L378) | `extern PostgresPollingStatusType PQcancelPoll ( PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelReset`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L382) | `extern void PQcancelReset ( PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelSocket`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L380) | `extern int PQcancelSocket ( const PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelStart`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L372) | `extern int PQcancelStart ( PGcancelConn * cancelConn )` |
| [`db\sql\PQcancelStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L379) | `extern ConnStatusType PQcancelStatus ( const PGcancelConn * cancelConn )` |
| [`db\sql\PQchangePassword`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L812) | `extern PGresult * PQchangePassword ( PGconn * conn , const char * user , const char * passwd )` |
| [`db\sql\PQclear`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L623) | `extern void PQclear ( PGresult * res )` |
| [`db\sql\PQclientEncoding`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L421) | `extern int PQclientEncoding ( const PGconn * conn )` |
| [`db\sql\PQclosePortal`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L618) | `extern PGresult * PQclosePortal ( PGconn * conn , const char * portal )` |
| [`db\sql\PQclosePrepared`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L617) | `extern PGresult * PQclosePrepared ( PGconn * conn , const char * stmt )` |
| [`db\sql\PQcmdStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L600) | `extern char * PQcmdStatus ( PGresult * res )` |
| [`db\sql\PQcmdTuples`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L603) | `extern char * PQcmdTuples ( PGresult * res )` |
| [`db\sql\PQconndefaults`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L346) | `extern PQconninfoOption * PQconndefaults ( void )` |
| [`db\sql\PQconnectPoll`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L328) | `extern PostgresPollingStatusType PQconnectPoll ( PGconn * conn )` |
| [`db\sql\PQconnectStart`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L325) | `extern PGconn * PQconnectStart ( const char * conninfo )` |
| [`db\sql\PQconnectStartParams`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L326) | `extern PGconn * PQconnectStartParams ( const char * const * keywords , const char * const * values , int expand_dbname )` |
| [`db\sql\PQconnectdb`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L331) | `extern PGconn * PQconnectdb ( const char * conninfo )` |
| [`db\sql\PQconnectdbParams`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L332) | `extern PGconn * PQconnectdbParams ( const char * const * keywords , const char * const * values , int expand_dbname )` |
| [`db\sql\PQconnectionNeedsPassword`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L418) | `extern int PQconnectionNeedsPassword ( const PGconn * conn )` |
| [`db\sql\PQconnectionUsedGSSAPI`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L420) | `extern int PQconnectionUsedGSSAPI ( const PGconn * conn )` |
| [`db\sql\PQconnectionUsedPassword`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L419) | `extern int PQconnectionUsedPassword ( const PGconn * conn )` |
| [`db\sql\PQconninfo`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L352) | `extern PQconninfoOption * PQconninfo ( PGconn * conn )` |
| [`db\sql\PQconninfoFree`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L355) | `extern void PQconninfoFree ( PQconninfoOption * connOptions )` |
| [`db\sql\PQconninfoParse`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L349) | `extern PQconninfoOption * PQconninfoParse ( const char * conninfo , char * * errmsg )` |
| [`db\sql\PQconsumeInput`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L534) | `extern int PQconsumeInput ( PGconn * conn )` |
| [`db\sql\PQcopyResult`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L637) | `extern PGresult * PQcopyResult ( const PGresult * src , int flags )` |
| [`db\sql\PQdb`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L399) | `extern char * PQdb ( const PGconn * conn )` |
| [`db\sql\PQdefaultAuthDataHook`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L817) | `extern int PQdefaultAuthDataHook ( PGauthData type , PGconn * conn , void * data )` |
| [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L831) | `extern int PQdefaultSSLKeyPassHook_OpenSSL ( char * buf , int size , PGconn * conn )` |
| [`db\sql\PQdescribePortal`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L612) | `extern PGresult * PQdescribePortal ( PGconn * conn , const char * portal )` |
| [`db\sql\PQdescribePrepared`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L611) | `extern PGresult * PQdescribePrepared ( PGconn * conn , const char * stmt )` |
| [`db\sql\PQdisplayTuples`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L671) | `extern void PQdisplayTuples ( const PGresult * res , FILE * fp , int fillAlign , const char * fieldSep , int printHeader , int quiet )` |
| [`db\sql\PQdsplen`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L725) | `extern int PQdsplen ( const char * s , int encoding )` |
| [`db\sql\PQencryptPassword`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L810) | `extern char * PQencryptPassword ( const char * passwd , const char * user )` |
| [`db\sql\PQencryptPasswordConn`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L811) | `extern char * PQencryptPasswordConn ( PGconn * conn , const char * passwd , const char * user , const char * algorithm )` |
| [`db\sql\PQendcopy`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L556) | `extern int PQendcopy ( PGconn * conn )` |
| [`db\sql\PQenterPipelineMode`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L537) | `extern int PQenterPipelineMode ( PGconn * conn )` |
| [`db\sql\PQenv2encoding`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L728) | `extern int PQenv2encoding ( void )` |
| [`db\sql\PQerrorMessage`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L414) | `extern char * PQerrorMessage ( const PGconn * conn )` |
| [`db\sql\PQescapeBytea`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L657) | `extern unsigned char * PQescapeBytea ( const unsigned char * from , size_t from_length , size_t * to_length )` |
| [`db\sql\PQescapeByteaConn`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L649) | `extern unsigned char * PQescapeByteaConn ( PGconn * conn , const unsigned char * from , size_t from_length , size_t * to_length )` |
| [`db\sql\PQescapeIdentifier`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L648) | `extern char * PQescapeIdentifier ( PGconn * conn , const char * str , size_t len )` |
| [`db\sql\PQescapeLiteral`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L647) | `extern char * PQescapeLiteral ( PGconn * conn , const char * str , size_t len )` |
| [`db\sql\PQescapeString`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L656) | `extern size_t PQescapeString ( char * to , const char * from , size_t length )` |
| [`db\sql\PQescapeStringConn`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L644) | `extern size_t PQescapeStringConn ( PGconn * conn , char * to , const char * from , size_t length , int * error )` |
| [`db\sql\PQexec`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L486) | `extern PGresult * PQexec ( PGconn * conn , const char * query )` |
| [`db\sql\PQexecParams`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L487) | `extern PGresult * PQexecParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )` |
| [`db\sql\PQexecPrepared`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L498) | `extern PGresult * PQexecPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )` |
| [`db\sql\PQexitPipelineMode`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L538) | `extern int PQexitPipelineMode ( PGconn * conn )` |
| [`db\sql\PQfformat`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L596) | `extern int PQfformat ( const PGresult * res , int field_num )` |
| [`db\sql\PQfinish`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L343) | `extern void PQfinish ( PGconn * conn )` |
| [`db\sql\PQflush`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L567) | `extern int PQflush ( PGconn * conn )` |
| [`db\sql\PQfmod`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L599) | `extern int PQfmod ( const PGresult * res , int field_num )` |
| [`db\sql\PQfn`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L573) | `extern PGresult * PQfn ( PGconn * conn , int fnid , int * result_buf , int * result_len , int result_is_int , const PQArgBlock * args , int nargs )` |
| [`db\sql\PQfname`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L592) | `extern char * PQfname ( const PGresult * res , int field_num )` |
| [`db\sql\PQfnumber`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L593) | `extern int PQfnumber ( const PGresult * res , const char * field_name )` |
| [`db\sql\PQfreeCancel`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L390) | `extern void PQfreeCancel ( PGcancel * cancel )` |
| [`db\sql\PQfreemem`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L626) | `extern void PQfreemem ( void * ptr )` |
| [`db\sql\PQfsize`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L598) | `extern int PQfsize ( const PGresult * res , int field_num )` |
| [`db\sql\PQftable`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L594) | `extern Oid PQftable ( const PGresult * res , int field_num )` |
| [`db\sql\PQftablecol`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L595) | `extern int PQftablecol ( const PGresult * res , int field_num )` |
| [`db\sql\PQftype`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L597) | `extern Oid PQftype ( const PGresult * res , int field_num )` |
| [`db\sql\PQfullProtocolVersion`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L412) | `extern int PQfullProtocolVersion ( const PGconn * conn )` |
| [`db\sql\PQgetAuthDataHook`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L816) | `extern PQauthDataHook_type PQgetAuthDataHook ( void )` |
| [`db\sql\PQgetCancel`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L387) | `extern PGcancel * PQgetCancel ( PGconn * conn )` |
| [`db\sql\PQgetCopyData`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L549) | `extern int PQgetCopyData ( PGconn * conn , char * * buffer , int async )` |
| [`db\sql\PQgetCurrentTimeUSec`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L716) | `extern pg_usec_time_t PQgetCurrentTimeUSec ( void )` |
| [`db\sql\PQgetResult`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L530) | `extern PGresult * PQgetResult ( PGconn * conn )` |
| [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L829) | `extern PQsslKeyPassHook_OpenSSL_type PQgetSSLKeyPassHook_OpenSSL ( void )` |
| [`db\sql\PQgetgssctx`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L444) | `extern void * PQgetgssctx ( PGconn * conn )` |
| [`db\sql\PQgetisnull`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L606) | `extern int PQgetisnull ( const PGresult * res , int tup_num , int field_num )` |
| [`db\sql\PQgetlength`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L605) | `extern int PQgetlength ( const PGresult * res , int tup_num , int field_num )` |
| [`db\sql\PQgetline`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L552) | `extern int PQgetline ( PGconn * conn , char * buffer , int length )` |
| [`db\sql\PQgetlineAsync`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L554) | `extern int PQgetlineAsync ( PGconn * conn , char * buffer , int bufsize )` |
| [`db\sql\PQgetssl`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L432) | `extern void * PQgetssl ( PGconn * conn )` |
| [`db\sql\PQgetvalue`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L604) | `extern char * PQgetvalue ( const PGresult * res , int tup_num , int field_num )` |
| [`db\sql\PQgssEncInUse`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L441) | `extern int PQgssEncInUse ( PGconn * conn )` |
| [`db\sql\PQhost`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L402) | `extern char * PQhost ( const PGconn * conn )` |
| [`db\sql\PQhostaddr`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L403) | `extern char * PQhostaddr ( const PGconn * conn )` |
| [`db\sql\PQinitOpenSSL`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L438) | `extern void PQinitOpenSSL ( int do_ssl , int do_crypto )` |
| [`db\sql\PQinitSSL`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L435) | `extern void PQinitSSL ( int do_init )` |
| [`db\sql\PQisBusy`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L533) | `extern int PQisBusy ( PGconn * conn )` |
| [`db\sql\PQisnonblocking`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L560) | `extern int PQisnonblocking ( const PGconn * conn )` |
| [`db\sql\PQisthreadsafe`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L561) | `extern int PQisthreadsafe ( void )` |
| [`db\sql\PQlibVersion`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L709) | `extern int PQlibVersion ( void )` |
| [`db\sql\PQmakeEmptyPGresult`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L636) | `extern PGresult * PQmakeEmptyPGresult ( PGconn * conn , ExecStatusType status )` |
| [`db\sql\PQmblen`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L719) | `extern int PQmblen ( const char * s , int encoding )` |
| [`db\sql\PQmblenBounded`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L722) | `extern int PQmblenBounded ( const char * s , int encoding )` |
| [`db\sql\PQnfields`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L590) | `extern int PQnfields ( const PGresult * res )` |
| [`db\sql\PQnotifies`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L544) | `extern PGnotify * PQnotifies ( PGconn * conn )` |
| [`db\sql\PQnparams`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L607) | `extern int PQnparams ( const PGresult * res )` |
| [`db\sql\PQntuples`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L589) | `extern int PQntuples ( const PGresult * res )` |
| [`db\sql\PQoidStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601) | `extern char * PQoidStatus ( const PGresult * res )` |
| [`db\sql\PQoidValue`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602) | `extern Oid PQoidValue ( const PGresult * res )` |
| [`db\sql\PQoptions`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L406) | `extern char * PQoptions ( const PGconn * conn )` |
| [`db\sql\PQparameterStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L409) | `extern const char * PQparameterStatus ( const PGconn * conn , const char * paramName )` |
| [`db\sql\PQparamtype`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L608) | `extern Oid PQparamtype ( const PGresult * res , int param_num )` |
| [`db\sql\PQpass`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L401) | `extern char * PQpass ( const PGconn * conn )` |
| [`db\sql\PQping`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L562) | `extern PGPing PQping ( const char * conninfo )` |
| [`db\sql\PQpingParams`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L563) | `extern PGPing PQpingParams ( const char * const * keywords , const char * const * values , int expand_dbname )` |
| [`db\sql\PQpipelineStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L417) | `extern PGpipelineStatus PQpipelineStatus ( const PGconn * conn )` |
| [`db\sql\PQpipelineSync`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L539) | `extern int PQpipelineSync ( PGconn * conn )` |
| [`db\sql\PQport`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L404) | `extern char * PQport ( const PGconn * conn )` |
| [`db\sql\PQprepare`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L495) | `extern PGresult * PQprepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )` |
| [`db\sql\PQprint`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L664) | `extern void PQprint ( FILE * fout , const PGresult * res , const PQprintOpt * po )` |
| [`db\sql\PQprintTuples`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L678) | `extern void PQprintTuples ( const PGresult * res , FILE * fout , int PrintAttNames , int TerseOutput , int colWidth )` |
| [`db\sql\PQprotocolVersion`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L411) | `extern int PQprotocolVersion ( const PGconn * conn )` |
| [`db\sql\PQputCopyData`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L547) | `extern int PQputCopyData ( PGconn * conn , const char * buffer , int nbytes )` |
| [`db\sql\PQputCopyEnd`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L548) | `extern int PQputCopyEnd ( PGconn * conn , const char * errormsg )` |
| [`db\sql\PQputline`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L553) | `extern int PQputline ( PGconn * conn , const char * string )` |
| [`db\sql\PQputnbytes`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L555) | `extern int PQputnbytes ( PGconn * conn , const char * buffer , int nbytes )` |
| [`db\sql\PQregisterThreadLock`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L470) | `extern pgthreadlock_t PQregisterThreadLock ( pgthreadlock_t newhandler )` |
| [`db\sql\PQrequestCancel`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L396) | `extern int PQrequestCancel ( PGconn * conn )` |
| [`db\sql\PQresStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L583) | `extern char * PQresStatus ( ExecStatusType status )` |
| [`db\sql\PQreset`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L366) | `extern void PQreset ( PGconn * conn )` |
| [`db\sql\PQresetPoll`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L363) | `extern PostgresPollingStatusType PQresetPoll ( PGconn * conn )` |
| [`db\sql\PQresetStart`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L362) | `extern int PQresetStart ( PGconn * conn )` |
| [`db\sql\PQresultAlloc`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L639) | `extern void * PQresultAlloc ( PGresult * res , size_t nBytes )` |
| [`db\sql\PQresultErrorField`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L588) | `extern char * PQresultErrorField ( const PGresult * res , int fieldcode )` |
| [`db\sql\PQresultErrorMessage`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L584) | `extern char * PQresultErrorMessage ( const PGresult * res )` |
| [`db\sql\PQresultMemorySize`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L640) | `extern size_t PQresultMemorySize ( const PGresult * res )` |
| [`db\sql\PQresultStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L582) | `extern ExecStatusType PQresultStatus ( const PGresult * res )` |
| [`db\sql\PQresultVerboseErrorMessage`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L585) | `extern char * PQresultVerboseErrorMessage ( const PGresult * res , PGVerbosity verbosity , PGContextVisibility show_context )` |
| [`db\sql\PQsendClosePortal`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L620) | `extern int PQsendClosePortal ( PGconn * conn , const char * portal )` |
| [`db\sql\PQsendClosePrepared`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L619) | `extern int PQsendClosePrepared ( PGconn * conn , const char * stmt )` |
| [`db\sql\PQsendDescribePortal`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L614) | `extern int PQsendDescribePortal ( PGconn * conn , const char * portal )` |
| [`db\sql\PQsendDescribePrepared`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L613) | `extern int PQsendDescribePrepared ( PGconn * conn , const char * stmt )` |
| [`db\sql\PQsendFlushRequest`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L540) | `extern int PQsendFlushRequest ( PGconn * conn )` |
| [`db\sql\PQsendPipelineSync`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L541) | `extern int PQsendPipelineSync ( PGconn * conn )` |
| [`db\sql\PQsendPrepare`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L518) | `extern int PQsendPrepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )` |
| [`db\sql\PQsendQuery`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L509) | `extern int PQsendQuery ( PGconn * conn , const char * query )` |
| [`db\sql\PQsendQueryParams`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L510) | `extern int PQsendQueryParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )` |
| [`db\sql\PQsendQueryPrepared`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L521) | `extern int PQsendQueryPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )` |
| [`db\sql\PQserverVersion`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L413) | `extern int PQserverVersion ( const PGconn * conn )` |
| [`db\sql\PQsetAuthDataHook`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L815) | `extern void PQsetAuthDataHook ( PQauthDataHook_type hook )` |
| [`db\sql\PQsetChunkedRowsMode`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L529) | `extern int PQsetChunkedRowsMode ( PGconn * conn , int chunkSize )` |
| [`db\sql\PQsetClientEncoding`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L422) | `extern int PQsetClientEncoding ( PGconn * conn , const char * encoding )` |
| [`db\sql\PQsetErrorContextVisibility`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L450) | `extern PGContextVisibility PQsetErrorContextVisibility ( PGconn * conn , PGContextVisibility show_context )` |
| [`db\sql\PQsetErrorVerbosity`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L447) | `extern PGVerbosity PQsetErrorVerbosity ( PGconn * conn , PGVerbosity verbosity )` |
| [`db\sql\PQsetNoticeProcessor`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L457) | `extern PQnoticeProcessor PQsetNoticeProcessor ( PGconn * conn , PQnoticeProcessor proc , void * arg )` |
| [`db\sql\PQsetNoticeReceiver`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L454) | `extern PQnoticeReceiver PQsetNoticeReceiver ( PGconn * conn , PQnoticeReceiver proc , void * arg )` |
| [`db\sql\PQsetResultAttrs`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L638) | `extern int PQsetResultAttrs ( PGresult * res , int numAttributes , PGresAttDesc * attDescs )` |
| [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L830) | `extern void PQsetSSLKeyPassHook_OpenSSL ( PQsslKeyPassHook_OpenSSL_type hook )` |
| [`db\sql\PQsetSingleRowMode`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L528) | `extern int PQsetSingleRowMode ( PGconn * conn )` |
| [`db\sql\PQsetTraceFlags`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L481) | `extern void PQsetTraceFlags ( PGconn * conn , int flags )` |
| [`db\sql\PQsetdbLogin`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L334) | `extern PGconn * PQsetdbLogin ( const char * pghost , const char * pgport , const char * pgoptions , const char * pgtty , const char * dbName , const char * login , const char * pwd )` |
| [`db\sql\PQsetnonblocking`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L559) | `extern int PQsetnonblocking ( PGconn * conn , int arg )` |
| [`db\sql\PQsetvalue`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L641) | `extern int PQsetvalue ( PGresult * res , int tup_num , int field_num , char * value , int len )` |
| [`db\sql\PQsocket`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L415) | `extern int PQsocket ( const PGconn * conn )` |
| [`db\sql\PQsocketPoll`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L712) | `extern int PQsocketPoll ( int sock , int forRead , int forWrite , pg_usec_time_t end_time )` |
| [`db\sql\PQsslAttribute`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L427) | `extern const char * PQsslAttribute ( PGconn * conn , const char * attribute_name )` |
| [`db\sql\PQsslAttributeNames`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L428) | `extern const char * const * PQsslAttributeNames ( PGconn * conn )` |
| [`db\sql\PQsslInUse`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L425) | `extern int PQsslInUse ( PGconn * conn )` |
| [`db\sql\PQsslStruct`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L426) | `extern void * PQsslStruct ( PGconn * conn , const char * struct_name )` |
| [`db\sql\PQstatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L407) | `extern ConnStatusType PQstatus ( const PGconn * conn )` |
| [`db\sql\PQtrace`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L473) | `extern void PQtrace ( PGconn * conn , FILE * debug_port )` |
| [`db\sql\PQtransactionStatus`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L408) | `extern PGTransactionStatusType PQtransactionStatus ( const PGconn * conn )` |
| [`db\sql\PQtty`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L405) | `extern char * PQtty ( const PGconn * conn )` |
| [`db\sql\PQunescapeBytea`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L652) | `extern unsigned char * PQunescapeBytea ( const unsigned char * strtext , size_t * retbuflen )` |
| [`db\sql\PQuntrace`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L474) | `extern void PQuntrace ( PGconn * conn )` |
| [`db\sql\PQuser`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L400) | `extern char * PQuser ( const PGconn * conn )` |
| [`db\sql\lo_close`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L690) | `extern int lo_close ( PGconn * conn , int fd )` |
| [`db\sql\lo_creat`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L695) | `extern Oid lo_creat ( PGconn * conn , int mode )` |
| [`db\sql\lo_create`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L696) | `extern Oid lo_create ( PGconn * conn , Oid lobjId )` |
| [`db\sql\lo_export`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L704) | `extern int lo_export ( PGconn * conn , Oid lobjId , const char * filename )` |
| [`db\sql\lo_import`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L702) | `extern Oid lo_import ( PGconn * conn , const char * filename )` |
| [`db\sql\lo_import_with_oid`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L703) | `extern Oid lo_import_with_oid ( PGconn * conn , const char * filename , Oid lobjId )` |
| [`db\sql\lo_lseek`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L693) | `extern int lo_lseek ( PGconn * conn , int fd , int offset , int whence )` |
| [`db\sql\lo_lseek64`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L694) | `extern int64_t lo_lseek64 ( PGconn * conn , int fd , int64_t offset , int whence )` |
| [`db\sql\lo_open`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L689) | `extern int lo_open ( PGconn * conn , Oid lobjId , int mode )` |
| [`db\sql\lo_read`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L691) | `extern int lo_read ( PGconn * conn , int fd , char * buf , size_t len )` |
| [`db\sql\lo_tell`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L697) | `extern int lo_tell ( PGconn * conn , int fd )` |
| [`db\sql\lo_tell64`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L698) | `extern int64_t lo_tell64 ( PGconn * conn , int fd )` |
| [`db\sql\lo_truncate`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L699) | `extern int lo_truncate ( PGconn * conn , int fd , size_t len )` |
| [`db\sql\lo_truncate64`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L700) | `extern int lo_truncate64 ( PGconn * conn , int fd , int64_t len )` |
| [`db\sql\lo_unlink`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L701) | `extern int lo_unlink ( PGconn * conn , Oid lobjId )` |
| [`db\sql\lo_write`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L692) | `extern int lo_write ( PGconn * conn , int fd , const char * buf , size_t len )` |
| [`db\sql\pg_char_to_encoding`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L821) | `extern int pg_char_to_encoding ( const char * name )` |
| [`db\sql\pg_encoding_to_char`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L822) | `extern const char * pg_encoding_to_char ( int encoding )` |
| [`db\sql\pg_valid_server_encoding_id`](../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L823) | `extern int pg_valid_server_encoding_id ( int encoding )` |

[All operator groups](../operators.en.md) · [SQL](db-sql.en.md)
