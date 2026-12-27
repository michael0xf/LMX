/* The cursor owns a page of typed driver results, a pending read and a
 * single-use write plan. Navigation never opens a transaction. */
#include "navigator.h"
#include "page.h"
#include "rows.h"
#include <stdlib.h>
#include <stdio.h>
#include <limits.h>
#include <string.h>

typedef struct Nav Nav;
struct Nav {
    LmxPage *page, *next, *behind;
    int behind_focus, reusing;
    int focus, requested, restore, back[2], origin[2];
    unsigned char marks[PAGE_ROWS];
    LmxPlan *plan;
    LmxRow selected[PAGE_ROWS];
    LmxCell replacement;
    Nav *target;
    int action, source;
    char *local, *display;
    char input[4096], note[DB_MESSAGE], question[1024], label[1024];
};

static int error(Nav *n, const char *why)
{
    snprintf(n->note, sizeof n->note, "%s", why);
    return 0;
}

static char *leaf(char *s)
{
    char *p = strrchr(s, '/');
    return p ? p + 1 : s;
}

void *lmnav_create(const char *directory, const char *file)
{
    Nav *n = calloc(1, sizeof *n);
    if (n && file && file[0]) {
        size_t len = strlen(directory) + strlen(file) + 2;
        n->local = malloc(len);
        if (!n->local) { free(n); return NULL; }
        snprintf(n->local, len, "%s/%s", directory, file);
    }
    return n;
}

void lmnav_free(void *handle)
{
    Nav *n = handle;
    if (!n) return;
    lmx_rows_free(n->plan);
    lmdb_destroy(n->behind);
    lmdb_destroy(n->page);
    lmdb_cancel(n->next);
    lmnav_clear(n);
    free(n->display);
    free(n->local);
    free(n);
}

int lmnav_level(void *handle)
{
    Nav *n = handle;
    return !n || !n->page ? 0 : n->page->table ? 2 : 1;
}

int lmnav_busy(void *handle) { return handle && ((Nav *)handle)->next; }
int lmnav_focus(void *handle) { return ((Nav *)handle)->focus; }
void lmnav_position(void *handle, int row)
{
    Nav *n = handle;
    if (n->focus != row && n->page && !n->page->command) n->note[0] = 0;
    n->focus = row;
}
int lmnav_offset(void *handle) { Nav *n = handle; return n->page ? n->page->q.offset : 0; }
int lmnav_count(void *handle)
{
    Nav *n = handle;
    if (!n->page) return 4;
    return n->page->count > PAGE_ROWS ? PAGE_ROWS : n->page->count;
}
int lmnav_cols(void *handle)
{
    Nav *n = handle;
    return n->page && n->page->cols ? n->page->cols : 1;
}

static int submit(Nav *n, LmxPage *p, int focus, int preserve, int reuse)
{
    if (!p) return error(n, "Out of memory");
    if (n->next || n->plan) { lmdb_destroy(p); return error(n, "Request pending"); }
    if (reuse) {
        p->session = n->page->session;
        memset(&n->page->session, 0, sizeof p->session);
    }
    if (!lmdb_submit(p)) {
        if (reuse) {
            n->page->session = p->session;
            memset(&p->session, 0, sizeof p->session);
        }
        lmdb_destroy(p);
        return error(n, "Cannot start reader");
    }
    n->next = p;
    n->reusing = reuse;
    n->requested = focus;
    n->restore = preserve;
    n->note[0] = 0;
    return 1;
}

/* A read-only request is constrained again by the SQLite authorizer on
 * the worker. Server commands and all other statements require review. */
int lmnav_readonly(void *handle, const char *text)
{
    Nav *n = handle;
    if (!n || !n->page || !n->page->session.base || !text) return 0;
    text += strspn(text, " \r\n\t");
    return sqlite3_strnicmp(text, "SELECT", 6) == 0 || sqlite3_strnicmp(text, "VALUES", 6) == 0;
}

int lmnav_command(void *handle, const char *text)
{
    Nav *n = handle;
    LmxPage *p;
    if (!n || !n->page || n->next || n->plan || !text || !*text) return 0;
    p = lmdb_request(NULL, n->page->q.address);
    if (!p) return error(n, "Out of memory");
    p->command = lmdb_dup(text);
    if (!p->command) { lmdb_destroy(p); return error(n, "Out of memory"); }
    p->readonly = lmnav_readonly(n, text);
    p->table = 1;
    return submit(n, p, 0, 0, 1);
}

static int same_key(const LmxRow *a, const LmxRow *b, const int *key)
{
    int i, found = 0;
    for (i = 0; i < a->cols; ++i) if (key ? key[i] : !strcmp(a->names[i], "_id")) {
        int j;
        LmxCell *x = &a->cells[i], *y;
        for (j = 0; j < b->cols; ++j) if (!strcmp(a->names[i], b->names[j])) break;
        if (j == b->cols) return 0;
        y = &b->cells[j];
        if (x->type == SQLITE_NULL ||
            x->type != y->type || x->integer != y->integer || x->real != y->real ||
            x->bytes != y->bytes || (x->bytes && memcmp(x->data, y->data, x->bytes))) return 0;
        found = 1;
    }
    return found;
}

int lmnav_tick(void *handle)
{
    Nav *n = handle;
    LmxPage *p, *old;
    int i, count;
    if (!n || !(p = n->next) || !lmdb_received(p)) return 0;
    n->next = NULL;
    old = n->page;
    if (*p->error) {
        error(n, p->error);
        if (old && n->reusing) {
            old->session = p->session;
            memset(&p->session, 0, sizeof p->session);
        }
        lmdb_destroy(p);
        return -1;
    }
    if (p->q.offset && !p->count) {
        LmxPage *earlier = lmdb_request(p, NULL);
        if (earlier) {
            earlier->q.offset -= PAGE_ROWS;
            earlier->session = p->session;
            memset(&p->session, 0, sizeof p->session);
        }
        lmdb_destroy(p);
        submit(n, earlier, PAGE_ROWS-1, 0, 0);
        return -1;
    }
    if (p->command && old && !old->command) n->behind_focus = n->focus;
    n->page = p;
    count = lmnav_count(n);
    n->focus = n->requested;
    if (n->restore && old && n->requested >= 0 && n->requested < old->count &&
        (old->key || (old->table && !strncmp(old->q.address, "mongodb://", 10)))) {
        for (i = 0; i < count; ++i)
            if (same_key(&old->rows[n->requested], &p->rows[i], old->key)) break;
        if (i < count) n->focus = i;
        else error(n, "Position changed: previous key not on this page");
    }
    if (n->focus >= count) n->focus = count-1;
    if (n->focus < 0) n->focus = 0;
    memset(n->marks, 0, sizeof n->marks);
    if (p->command) {
        if (old && !old->command) n->behind = old;
        else lmdb_destroy(old);
        if (!p->cols && p->session.base)
            snprintf(n->note, sizeof n->note, "Command completed. Changes: %lld", (long long)p->changes);
        else error(n, count == 0 ? "Command completed (0 rows)" :
                   p->count > PAGE_ROWS ? "First 64 rows. Refine the query" : "Query completed");
    } else {
        lmdb_destroy(old);
        lmdb_destroy(n->behind);
        n->behind = NULL;
    }
    return 1;
}

void lmnav_cancel(void *handle)
{
    Nav *n = handle;
    int uncertain = n->next && n->next->command && !n->next->readonly;
    lmdb_cancel(n->next);
    n->next = NULL;
    error(n, uncertain ? "Stopped waiting. Check outcome before retry" : "Cancelled");
}

int lmnav_open(void *handle, const char *address)
{
    Nav *n = handle;
    if (!address) address = n->local;
    if (!address || !*address) return error(n, "F2: enter an existing SQLite path or server URL");
    if (!strcmp(address, ":memory:") || !strncmp(address, "file:", 5))
        return error(n, "Choose an existing SQLite file");
    return submit(n, lmdb_request(NULL, address), 0, 0, 0);
}

int lmnav_enter(void *handle, int row)
{
    Nav *n = handle;
    LmxPage *p, *old = n->page;
    LmxCell *c;
    int depth;
    if (!old) return lmnav_open(n, NULL);
    if (old->table || row < 0 || row >= lmnav_count(n) || old->q.depth >= 2) return 0;
    c = old->rows[row].cells;
    if (!c || c->type != SQLITE_TEXT || !c->data || memchr(c->data, 0, c->bytes))
        return error(n, "Invalid object name");
    p = lmdb_request(old, NULL);
    if (!p) return error(n, "Out of memory");
    depth = p->q.depth++;
    n->back[depth] = row;
    n->origin[depth] = p->q.offset;
    p->q.offset = 0;
    p->q.path[depth] = lmdb_dup(c->data);
    if (!p->q.path[depth]) { lmdb_destroy(p); return error(n, "Out of memory"); }
    return submit(n, p, 0, 0, 1);
}

void lmnav_up(void *handle)
{
    Nav *n = handle;
    LmxPage *old = n->page, *p;
    int i, depth;
    if (!old) return;
    if (old->command && n->behind) {
        n->page = n->behind;
        n->behind = NULL;
        n->page->session = old->session;
        memset(&old->session, 0, sizeof old->session);
        lmdb_destroy(old);
        lmnav_refresh(n, n->behind_focus);
        return;
    }
    if (!old->q.depth) {
        lmdb_destroy(old);
        n->page = NULL;
        n->note[0] = 0;
        n->focus = 0;
        memset(n->marks, 0, sizeof n->marks);
        return;
    }
    p = lmdb_request(NULL, old->q.address);
    if (!p) { error(n, "Out of memory"); return; }
    depth = p->q.depth = old->q.depth-1;
    for (i = 0; i < depth; ++i) {
        p->q.path[i] = lmdb_dup(old->q.path[i]);
        if (!p->q.path[i]) { lmdb_destroy(p); error(n, "Out of memory"); return; }
    }
    p->q.offset = n->origin[depth];
    submit(n, p, n->back[depth], 0, 1);
}

void lmnav_refresh(void *handle, int row)
{
    Nav *n = handle;
    if (n->page && n->page->command) { error(n, "F9 in the editor runs the query"); return; }
    if (n->page) submit(n, lmdb_request(n->page, NULL), row, 1, 1);
}

void lmnav_page(void *handle, int direction)
{
    Nav *n = handle;
    LmxPage *p;
    if (n->page && n->page->command) return;
    if (!n->page || (direction < 0 && !n->page->q.offset) ||
        (direction > 0 && (n->page->count <= PAGE_ROWS || n->page->q.offset > INT_MAX-2*PAGE_ROWS))) return;
    if (lmnav_marked(n)) { error(n, "Finish the marked rows on this page first"); return; }
    p = lmdb_request(n->page, NULL);
    if (p) p->q.offset += direction * PAGE_ROWS;
    submit(n, p, direction < 0 ? PAGE_ROWS-1 : 0, 0, 1);
}

void lmnav_sort(void *handle, int col)
{
    Nav *n = handle;
    LmxPage *p;
    if (n->page && n->page->command) { error(n, "Use ORDER BY in the editor"); return; }
    if (!n->page || col < 0 || col >= n->page->cols) return;
    p = lmdb_request(n->page, NULL);
    if (!p) { error(n, "Out of memory"); return; }
    p->q.descending = p->q.order && !strcmp(p->q.order, n->page->names[col]) && !p->q.descending;
    free(p->q.order);
    p->q.order = lmdb_dup(n->page->names[col]);
    if (!p->q.order) { lmdb_destroy(p); error(n, "Out of memory"); return; }
    p->q.offset = 0;
    submit(n, p, 0, 0, 1);
}

static LmxCell *at(Nav *n, int row, int col)
{
    LmxRow *r;
    int i;
    if (!n->page || col < 0 || col >= n->page->cols || row < 0 || row >= lmnav_count(n)) return NULL;
    r = &n->page->rows[row];
    if (col < r->cols && !strcmp(r->names[col], n->page->names[col])) return r->cells + col;
    for (i = 0; i < r->cols; ++i)
        if (!strcmp(r->names[i], n->page->names[col])) return r->cells + i;
    return NULL;
}

void lmnav_filter(void *handle, int row, int col, const char *input)
{
    Nav *n = handle;
    LmxPage *p;
    LmxCell *v = at(n, row, col), parsed;
    if (n->page && n->page->command) { error(n, "Use WHERE in the editor"); return; }
    if (!n->page || (input && (col < 0 || col >= n->page->cols))) return;
    p = lmdb_request(n->page, NULL);
    if (!p) { error(n, "Out of memory"); return; }
    free(p->q.where); p->q.where = NULL;
    free(p->q.operand); p->q.operand = NULL;
    p->q.comparison = NULL;
    if (input) {
        p->q.storage = v && v->type != SQLITE_NULL ? v->type : SQLITE_TEXT;
        p->q.comparison = "=";
        if (!strcmp(input, "NULL")) { p->q.comparison = "IS NULL"; p->q.storage = SQLITE_NULL; }
        else if (!strncmp(input, ">=", 2)) { input += 2; p->q.comparison = ">="; }
        else if (!strncmp(input, "<=", 2)) { input += 2; p->q.comparison = "<="; }
        else if (*input == '=') input++;
        p->q.operand = lmdb_dup(input);
        p->q.where = lmdb_dup(n->page->names[col]);
        if (!p->q.operand || !p->q.where || !lmdb_parse(&parsed, p->q.storage, p->q.operand)) {
            lmdb_destroy(p); error(n, "Invalid filter value for this column"); return;
        }
    }
    p->q.offset = 0;
    submit(n, p, 0, 0, 1);
}

int lmnav_marked(void *handle)
{
    Nav *n = handle;
    int i, count = 0;
    for (i = 0; i < PAGE_ROWS; ++i) count += n->marks[i];
    return count;
}

int lmnav_mark(void *handle, int row, int toggle)
{
    Nav *n = handle;
    if (row < 0 || row >= lmnav_count(n)) return 0;
    if (toggle) { n->marks[row] ^= 1; n->note[0] = 0; }
    return n->marks[row];
}

char *lmnav_title(void *handle)
{
    Nav *n = handle;
    LmxQuery *q;
    char *name;
    if (!n->page) return "Databases / Базы данных";
    q = &n->page->q;
    name = n->page->session.base || !strstr(q->address, "://") ?
           leaf(q->address) : !strncmp(q->address, "mysql:", 6) ? "MySQL" :
           !strncmp(q->address, "postgres", 8) ? "PostgreSQL" : "MongoDB";
    if (*n->page->server_name) name = n->page->server_name;
    if (n->page->command) {
        snprintf(n->label, sizeof n->label, "Query result / %s   Backspace: table", name);
        return n->label;
    }
    snprintf(n->label, sizeof n->label, "%s%s%s%s%s%s",
             !strstr(q->address, "://") ? "SQLite " : "", name,
             q->depth ? " / " : "", q->depth ? q->path[0] : "",
             q->depth > 1 ? " / " : "", q->depth > 1 ? q->path[1] : "");
    return n->label;
}

char *lmnav_status(void *handle)
{
    Nav *n = handle;
    LmxQuery *q;
    if (n->next) return "Reading...  Esc Cancel";
    if (*n->note) return n->note;
    if (!n->page) return "Enter Open   F2 Path / URL   Esc Files";
    q = &n->page->q;
    snprintf(n->label, sizeof n->label, "%d-%d%s  %d marked  %s%s%s  %s%s",
             q->offset + (n->page->count != 0), q->offset + lmnav_count(n),
             n->page->count > PAGE_ROWS ? "+" : "", lmnav_marked(n),
             q->where ? q->where : "", q->where ? q->comparison : "",
             q->where && q->storage != SQLITE_NULL ? q->operand : "",
             q->order ? q->order : "", q->order ? (q->descending ? " DESC" : " ASC") : "");
    return n->label;
}

char *lmnav_header(void *handle, int col)
{
    Nav *n = handle;
    if (!n->page) return "Connections";
    return col < 0 || col >= n->page->cols ? "(empty)" : n->page->names[col];
}

char *lmnav_type(void *handle, int row, int col)
{
    Nav *n = handle;
    LmxCell *v = at(n, row, col);
    const char *kind = !v ? "absent" : v->type == SQLITE_BLOB ? "BLOB" :
        v->type == SQLITE_INTEGER ? "INTEGER" : v->type == SQLITE_FLOAT ? "REAL" :
        v->type == SQLITE_TEXT ? "TEXT" : "NULL";
    if (v && (v->type == SQLITE_BLOB || v->type == SQLITE_TEXT))
        snprintf(n->label, sizeof n->label, "%s  %s  %d bytes", lmnav_header(n, col), kind, v->bytes);
    else snprintf(n->label, sizeof n->label, "%s  %s", lmnav_header(n, col), kind);
    return n->label;
}

char *lmnav_text(void *handle, int row, int col)
{
    Nav *n = handle;
    LmxCell *v;
    if (!n->page) {
        if (row == 0) {
            snprintf(n->label, sizeof n->label, "SQLite   %s", n->local ? leaf(n->local) : "Open file...");
            return n->label;
        }
        return row == 1 ? "PostgreSQL" : row == 2 ? "MySQL" : "MongoDB";
    }
    v = at(n, row, col);
    if (!v) return "<absent>";
    if (v->type == SQLITE_NULL) return "NULL";
    if (v->type == SQLITE_INTEGER)
        snprintf(n->label, sizeof n->label, "%lld", (long long)v->integer);
    else if (v->type == SQLITE_FLOAT)
        sqlite3_snprintf(sizeof n->label, n->label, "%!.17g", v->real);
    else if (v->type == SQLITE_TEXT && !memchr(v->data, 0, v->bytes))
        return v->bytes ? v->data : "\"\"";
    else {
        static const char digits[] = "0123456789ABCDEF";
        int i;
        unsigned char *b = v->data;
        char *buf = realloc(n->display, (size_t)v->bytes * 2 + 4);
        if (!buf) return "<no memory>";
        n->display = buf;
        buf[0] = v->type == SQLITE_BLOB ? 'X' : 'T';
        buf[1] = 39;
        for (i = 0; i < v->bytes; ++i) {
            buf[2*i+2] = digits[b[i]>>4];
            buf[2*i+3] = digits[b[i]&15];
        }
        buf[2*i+2] = 39;
        buf[2*i+3] = 0;
        return buf;
    }
    return n->label;
}

char *lmnav_copy(void *handle, int row, int col)
{
    Nav *n = handle;
    LmxCell *v = at(n, row, col);
    if (!v || v->type == SQLITE_BLOB ||
        (v->type == SQLITE_TEXT && memchr(v->data, 0, v->bytes))) {
        error(n, "Cell cannot be copied as text");
        return NULL;
    }
    return lmdb_dup(v->type == SQLITE_TEXT ? v->data : lmnav_text(n, row, col));
}

char *lmnav_input(void *handle) { return ((Nav *)handle)->input; }

void lmnav_clear(void *handle)
{
    Nav *n = handle;
    volatile char *s = n->input;
    size_t i;
    for (i = 0; i < sizeof n->input; ++i) s[i] = 0;
}

int lmnav_edit(void *handle, int row, int col)
{
    Nav *n = handle;
    LmxCell *v = at(n, row, col);
    char *s;
    if (n->page && n->page->command) return error(n, "Query result is read-only");
    if (!v || !n->page->session.base) return error(n, "Choose an editable SQLite cell");
    if (n->page->key && n->page->key[col]) return error(n, "Primary key is read-only");
    if (v->type == SQLITE_BLOB) return error(n, "BLOB is read-only");
    lmnav_clear(n);
    if (v->type == SQLITE_NULL) return 2;
    s = lmnav_copy(n, row, col);
    if (!s) return 0;
    if (strlen(s) >= sizeof n->input || strpbrk(s, "\n\r")) {
        free(s);
        return error(n, "Value does not fit a single input line");
    }
    strcpy(n->input, s);
    free(s);
    return 1;
}

int lmnav_prepare(void *handle, void *peer, int action, int row, int col, int as_null)
{
    Nav *n = handle, *target = action == LMX_ROWS_COPY ? peer : n;
    LmxPage *p = n->page, *to;
    LmxCell *value = NULL;
    int i, count = 0, rc, length, marked = lmnav_marked(n);
    const char *table;
    if (p && p->command) return error(n, "Query result is read-only");
    if (n->plan || n->next || !p || !p->table || row < 0 || row >= lmnav_count(n))
        return error(n, "Select a row");
    if (!target || target->next || !(to = target->page) || !to->table ||
        !to->session.base || to->q.depth != 1)
        return error(n, "Open a writable SQLite table in the destination");
    if (!lmdb_current(p)) return error(n, "Database changed. Refresh source (Ctrl+R)");
    if (to != p && !lmdb_current(to)) return error(n, "Database changed. Refresh destination (Ctrl+R)");
    table = to->q.path[0];
    if (action == LMX_ROWS_EDIT) {
        LmxCell *old = at(n, row, col);
        if (!old || old->type == SQLITE_BLOB) return error(n, "Cannot edit this field");
        value = &n->replacement;
        if (!lmdb_parse(value, as_null ? SQLITE_NULL :
                        old->type == SQLITE_NULL ? SQLITE_TEXT : old->type, n->input))
            return error(n, "Invalid value for the original type");
    }
    for (i = 0; i < lmnav_count(n); i++)
        if ((marked && !value) ? n->marks[i] : i == row) n->selected[count++] = p->rows[i];
    n->note[0] = 0;
    rc = lmx_rows_prepare(to->session.base, table, action, n->selected, count, col, value,
                          &n->plan, n->note, sizeof n->note);
    if (!rc) return 0;
    if (!lmdb_current(to)) {
        lmx_rows_free(n->plan);
        n->plan = NULL;
        return error(n, "Database changed. Refresh destination (Ctrl+R)");
    }
    n->action = action;
    n->target = target;
    n->source = row;
    if (rc == 2)
        length = snprintf(n->question, sizeof n->question, "Overwrite %d of %d row(s) %s in %s / %s?",
                 lmx_rows_conflicts(n->plan), count, lmx_rows_conflict_key(n->plan),
                 leaf(to->q.address), table);
    else if (value)
        length = snprintf(n->question, sizeof n->question, "Save %s / %s: %s -> %s?", table,
                 p->names[col], lmnav_text(n, row, col), as_null ? "NULL" : n->input);
    else
        length = snprintf(n->question, sizeof n->question, "%s %d row(s) %s %s / %s?",
                 action == LMX_ROWS_COPY ? "Copy" : "Delete", count,
                 action == LMX_ROWS_COPY ? "to" : "from", leaf(to->q.address), table);
    if (length < 0 || (size_t)length >= sizeof n->question) {
        lmx_rows_free(n->plan);
        n->plan = NULL;
        n->target = NULL;
        return error(n, "Confirmation too long. No changes made");
    }
    return rc;
}

char *lmnav_question(void *handle) { return ((Nav *)handle)->question; }

int lmnav_apply(void *handle, int accept)
{
    Nav *n = handle, *target = n->target;
    int ok = 0;
    if (!n->plan) return 0;
    if (accept && n != target && !lmdb_current(n->page))
        error(n, "Database changed. Refresh source (Ctrl+R)");
    else if (accept) ok = lmx_rows_apply(n->plan, n->note, sizeof n->note);
    else error(n, "Cancelled");
    lmx_rows_free(n->plan);
    n->plan = NULL;
    n->target = NULL;
    lmnav_clear(n);
    if (ok) {
        memset(n->marks, 0, sizeof n->marks);
        lmnav_refresh(target, n == target ? n->source : target->focus);
        error(n, n->action == LMX_ROWS_COPY ? "Copied" : n->action == LMX_ROWS_EDIT ? "Saved" : "Deleted");
    }
    return ok;
}
