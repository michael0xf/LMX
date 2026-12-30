/* The panel owns a page of typed driver results, a pending read and a
 * single-use write plan. Navigation never opens a transaction. */
#include "navigator.h"
#include "page.h"
#include "transfer.h"
#include <stdlib.h>
#include <stdio.h>
#include <limits.h>
#include <string.h>

typedef struct { int row, col; } Mark;
typedef struct Nav Nav;
struct Nav {
    LmxPage *page, *next, *behind;
    int behind_focus, reusing;
    int focus, requested, restore, back[2], origin[2];
    unsigned char marks[PAGE_ROWS];
    Mark *cells; /* Explicit marks in display order, independent of focus. */
    int cell_count;
    LmxTransfer *plan;
    Nav *target, *owner;
    int source, column, cancelled, cell;
    char *local, *display;
    char input[4096], note[DB_MESSAGE], question[1024], label[1024];
};

static void clear_marks(Nav *n)
{
    memset(n->marks, 0, sizeof n->marks);
    free(n->cells);
    n->cells = NULL;
    n->cell_count = 0;
}

static int finish_write(Nav *n);
static void drop_write(Nav *n)
{
    if (n->target) n->target->owner = NULL;
    n->target = NULL;
    lmdb_dispose_transfer(n->plan);
    n->plan = NULL;
    lmnav_clear(n);
}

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
    /* A transfer borrows both pages until the reply is published. */
    Nav *owner = n->owner ? n->owner : n;
    if (owner->plan) {
        if (owner->next) {
            while (!lmdb_received(owner->next)) sqlite3_sleep(2);
            lmdb_destroy(owner->next);
            owner->next = NULL;
        }
        drop_write(owner);
    }
    lmdb_destroy(n->behind);
    lmdb_destroy(n->page);
    lmdb_cancel(n->next);
    lmnav_clear(n);
    free(n->display);
    free(n->local);
    free(n->cells);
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
    if (n->next || n->plan || n->owner) { lmdb_destroy(p); return error(n, "Request pending"); }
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
static int access_for(Nav *n,const char *text)
{
    return n && n->page ? lmdb_statement_access(n->page->session.base,text) : 0;
}
int lmnav_readonly(void *n,const char *text) { return access_for(n,text)==1; }
int lmnav_command_system(void *n,const char *text) { return access_for(n,text)==2; }
int lmnav_system(void *handle)
{
    Nav *n=handle;
    if (!n || !n->page || !n->page->session.base) return 0;
    LmxQuery *q=&n->page->q;
    return (q->depth && q->path[0] && !sqlite3_strnicmp(q->path[0],"sqlite_",7)) ||
        lmdb_system_database(n->page->session.base);
}
int lmnav_write_system(void *handle,void *peer,int action)
{
    Nav *n=handle;
    if (!n) return 0;
    if (!action && n->plan) { action=n->plan->action; peer=n->target; }
    if (action==LMX_ROWS_COPY || action==LMX_CELL_COPY) return lmnav_system(peer);
    if (action==LMX_ROWS_MOVE || action==LMX_CELL_MOVE) return lmnav_system(n) || lmnav_system(peer);
    return lmnav_system(n);
}
static int command(Nav *n,const char *text,int approved)
{
    LmxPage *p;
    if (!n || !n->page || n->next || n->plan || !text || !*text) return 0;
    int access=access_for(n,text);
    if (access==2 && !approved) return error(n,"Root confirmation required");
    p = lmdb_request(NULL, n->page->q.address);
    if (!p) return error(n, "Out of memory");
    p->command = lmdb_dup(text);
    if (!p->command) { lmdb_destroy(p); return error(n, "Out of memory"); }
    p->readonly = access==1;
    p->root = approved;
    p->table = 1;
    return submit(n, p, 0, 0, 1);
}

int lmnav_command(void *n,const char *text) { return command(n,text,0); }
int lmnav_command_root(void *n,const char *text) { return command(n,text,1); }

int lmnav_tick(void *handle)
{
    Nav *n = handle;
    LmxPage *p, *old;
    int i, count;
    if (!n || !(p = n->next) || !lmdb_received(p)) return 0;
    n->next = NULL;
    if (p->work) {
        lmdb_destroy(p);
        int confirm = !n->plan->apply && !n->cancelled && n->plan->result;
        return finish_write(n) && confirm ? 2 : -2;
    }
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
        (old->key || (old->table && !strncmp(old->q.address, "mongodb", 7)))) {
        for (i = 0; i < count; ++i)
            if (lmdb_same_key(&old->rows[n->requested], &p->rows[i], old->key)) break;
        if (i < count) n->focus = i;
        else error(n, "Position changed: previous key not on this page");
    }
    if (n->focus >= count) n->focus = count-1;
    if (n->focus < 0) n->focus = 0;
    clear_marks(n);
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
    if (n->plan) {
        if (!n->plan->apply) n->cancelled = 1;
        return;
    }
    int uncertain = n->next && n->next->command && !n->next->readonly;
    lmdb_cancel(n->next);
    n->next = NULL;
    error(n, uncertain ? "Stopped waiting. Check outcome before retry" : "Cancelled");
}

int lmnav_open(void *handle, const char *address)
{
    Nav *n = handle;
    if (!address) address = n->local;
#ifdef _WIN32
    /* The Commander file port uses /C:/... for a drive path. */
    if (address && address[0]=='/' && address[1] && address[2]==':') address++;
#endif
    if (!address || !*address) return error(n, "F2: enter an existing SQLite path or server URL");
    if (!strcmp(address, ":memory:") || !strncmp(address, "file:", 5))
        return error(n, "Choose an existing SQLite file");
    return submit(n, lmdb_request(NULL, address), 0, 0, 0);
}

int lmnav_local(void *handle)
{
    Nav *n = handle;
    return n && n->local != NULL;
}

int lmnav_sqlite(void *handle)
{
    Nav *n = handle;
    return n && n->page && n->page->session.base != NULL;
}

static int enter_object(Nav *n, int row, const char *name)
{
    LmxPage *p = lmdb_request(n->page, NULL);
    int depth;
    if (!p) return error(n, "Out of memory");
    depth = p->q.depth++;
    n->back[depth] = row;
    n->origin[depth] = p->q.offset;
    p->q.offset = 0;
    p->q.path[depth] = lmdb_dup(name);
    if (!p->q.path[depth]) { lmdb_destroy(p); return error(n, "Out of memory"); }
    return submit(n, p, 0, 0, 1);
}

int lmnav_schema(void *handle, int row)
{
    Nav *n = handle;
    if (!lmnav_sqlite(n) || lmnav_level(n) != 1 || n->page->q.depth != 0) return 0;
    return enter_object(n, row, "sqlite_schema");
}

int lmnav_enter(void *handle, int row)
{
    Nav *n = handle;
    LmxPage *old = n->page;
    LmxCell *c;
    if (!old) return lmnav_open(n, NULL);
    if (old->table || row < 0 || row >= lmnav_count(n) || old->q.depth >= 2) return 0;
    c = old->rows[row].cells;
    if (!c || c->type != SQLITE_TEXT || !c->data || memchr(c->data, 0, c->bytes))
        return error(n, "Invalid object name");
    return enter_object(n, row, c->data);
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
        clear_marks(n);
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
    if (lmnav_marked(n) || n->cell_count) { error(n, "Finish the marked rows or cells on this page first"); return; }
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

int lmnav_marked_cells(void *handle) { return ((Nav *)handle)->cell_count; }

int lmnav_mark_cell(void *handle, int row, int col, int toggle)
{
    Nav *n = handle;
    int i = 0, end = n->cell_count;
    while (i < end) {
        int m = i + (end - i) / 2;
        Mark p = n->cells[m];
        if (p.row < row || (p.row == row && p.col < col)) i = m + 1;
        else end = m;
    }
    int marked = i < n->cell_count && n->cells[i].row == row && n->cells[i].col == col;
    if (!toggle || n->plan || n->owner || n->next) return marked;
    n->note[0] = 0;
    if (marked) {
        --n->cell_count;
        memmove(n->cells + i, n->cells + i + 1, (size_t)(n->cell_count - i) * sizeof(Mark));
        return 0;
    }
    if (!at(n, row, col) || !n->page->table || n->page->command)
        return error(n, "Choose a table cell to mark");
    if (n->cell_count >= INT_MAX / (int)sizeof(Mark)) return error(n, "Too many marks");
    Mark *v = realloc(n->cells, (size_t)(n->cell_count + 1) * sizeof(Mark));
    if (!v) return error(n, "Out of memory");
    n->cells = v;
    memmove(v + i + 1, v + i, (size_t)(n->cell_count - i) * sizeof(Mark));
    ++n->cell_count;
    v[i] = (Mark){row, col};
    return 1;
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
    if (n->plan && n->next)
        return n->plan->apply ? "Writing..." : n->cancelled ? "Cancelling..." : "Checking...  Esc Cancel";
    if (n->next) return "Reading...  Esc Cancel";
    if (*n->note) return n->note;
    if (!n->page) return "Enter Open   F2 Path / URL   Esc Files";
    q = &n->page->q;
    snprintf(n->label, sizeof n->label, "%d-%d%s  %d marked  %d cells  %s%s%s  %s%s",
             q->offset + (n->page->count != 0), q->offset + lmnav_count(n),
             n->page->count > PAGE_ROWS ? "+" : "", lmnav_marked(n), n->cell_count,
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
    if (!v || v->representation) return error(n, "Choose an editable cell");
    if (n->page->rows[row].bson && !strcmp(n->page->names[col], "_id"))
        return error(n, "Primary key is read-only");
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

/* A BSON document's own field order can differ from the grid. */
static int column_index(Nav *n, int row, int col)
{
    LmxCell *v = at(n, row, col);
    return v ? (int)(v - n->page->rows[row].cells) : -1;
}

static int describe_write(Nav *n)
{
    LmxTransfer *t = n->plan;
    LmxPage *d = t->to;
    const char *table = d->q.path[d->q.depth - 1];
    const char *base = d->session.base ? leaf(d->q.address) : d->server_name;
    int op = t->action, move = op == LMX_ROWS_MOVE || op == LMX_CELL_MOVE;
    const char *how = move ? "Move" : "Copy";
    const char *alias = t->alias ? t->alias : "";
    const char *oid = t->oid ? " ObjectId -> hex" : "";
    int len;
    if (op == LMX_CELLS_CLEAR) {
        len = snprintf(n->question, sizeof n->question,
                       "Set %d marked cell(s) to NULL in %d row(s) of %s / %s?",
                       t->source_count, t->count, base, table);
    } else if (t->source_count) {
        const char *clear = move ? ", clear marked cells to NULL" : "";
        if (t->targets)
            len = snprintf(n->question, sizeof n->question,
                           "%s %d marked cells from %d row(s) -> %d %s row(s) by name, overwrite %d%s%s?",
                           how, t->source_count, t->count, t->targets, table, t->conflicts, clear, oid);
        else
            len = snprintf(n->question, sizeof n->question,
                           "%s %d marked cells -> %d new row(s) in %s / %s%s%s?",
                           how, t->source_count, t->count, base, table, clear, oid);
    } else if (t->edit_count) {
        len = snprintf(n->question, sizeof n->question,
                       "%s %d cell(s) %s -> %d marked cell(s) in %s.%s, overwrite %d%s%s?",
                       how, t->count, t->selected->names[t->column], t->edit_count, table, t->marked_column,
                       t->conflicts, move ? ", clear source to NULL" : "", oid);
    } else if ((op == LMX_CELL_COPY || op == LMX_CELL_MOVE) && !t->targets) {
        len = snprintf(n->question, sizeof n->question,
                       "%s %d cell(s) -> %d new row(s) in %s / %s.%s%s%s?",
                       how, t->count, t->count, base, table, t->selected->names[t->column],
                       move ? ", clear source to NULL" : "", oid);
    } else if (op == LMX_CELL_COPY || op == LMX_CELL_MOVE) {
        len = snprintf(n->question, sizeof n->question,
                       "%s %d cell(s) %s -> %d %s.%s, overwrite %d%s%s?",
                       how, t->count, t->selected->names[t->column], t->targets, table,
                       t->recipients->names[t->dest_column], t->conflicts,
                       move ? ", clear source to NULL" : "", oid);
    } else if (op == LMX_ROWS_EDIT)
        len = snprintf(n->question, sizeof n->question, "Save %s / %s: %s -> %s?",
                       table, t->selected->names[t->column],
                       lmnav_text(n, n->source, n->column),
                       t->value.type == SQLITE_NULL ? "NULL" : n->input);
    else if (t->conflicts)
        len = snprintf(n->question, sizeof n->question, "%sOverwrite %d of %d row(s) %s%s %s in %s / %s?",
                       move ? "Move: " : "", t->conflicts, t->count, alias, oid, t->key, base, table);
    else
        len = snprintf(n->question, sizeof n->question, "%s %d row(s) %s%s %s %s / %s?",
                       op == LMX_ROWS_DELETE ? "Delete" : how, t->count, alias, oid,
                       op == LMX_ROWS_DELETE ? "from" : "to", base, table);
    if (len < 0 || (size_t)len >= sizeof n->question)
        return error(n, "Confirmation too long. No changes made");
    return t->result;
}

static int finish_write(Nav *n)
{
    LmxTransfer *t = n->plan;
    Nav *target = n->target;
    int ok = t->result, op = t->action;
    int move = op == LMX_ROWS_MOVE || op == LMX_CELL_MOVE;
    int changed = t->apply && (ok || t->committed);
    int refresh_source = move || t->same_file;
    if (n->cancelled) ok = error(n, "Cancelled");
    else if (!ok) error(n, t->error);
    else if (!t->apply) {
        ok = describe_write(n);
        if (ok) return ok;
    }
    drop_write(n);
    if (changed) {
        n->cell = 0;
        char msg[DB_MESSAGE];
        snprintf(msg, sizeof msg, "%s", n->note);
        clear_marks(n);
        lmnav_refresh(target, n == target ? n->source : target->focus);
        if (refresh_source && target != n) lmnav_refresh(n, n->source);
        error(n, !ok ? msg : move ? "Moved" : op == LMX_CELLS_CLEAR ? "Marked cells set to NULL" :
                 op == LMX_ROWS_EDIT ? "Saved" :
                 op == LMX_ROWS_DELETE ? "Deleted" : "Copied");
    }
    return ok;
}

static int run_write(Nav *n, int async)
{
    LmxTransfer *t = n->plan;
    if (async && (!t->from->session.base || !t->to->session.base)) {
        LmxPage *p = lmdb_request(NULL, "");
        if (p) {
            p->job = t;
            p->work = lmdb_transfer;
            if (lmdb_submit(p)) { n->next = p; return 3; }
            lmdb_destroy(p);
        }
        drop_write(n);
        return error(n, "Cannot start database worker");
    }
    lmdb_transfer(t);
    return finish_write(n);
}

/* Marks are sorted by visible row and column. Store the row snapshot
   once, even when several cells in that row are selected. Only one
   panel can supply individual marks in a transfer. */
static int collect_cells(Nav *panel, LmxTransfer *t, int source)
{
    int count = panel->cell_count;
    int *total = source ? &t->count : &t->targets;
    int *columns = source ? t->src_columns : t->dst_columns;
    LmxRow *rows = source ? t->selected : t->recipients;
    /* A destination may need one extra slot per row when moving a
       different column within that very record. */
    LmxEdit *edits = calloc((size_t)count + (source ? 0 : PAGE_ROWS), sizeof *edits);
    if (!edits) return 0;
    if (source) {
        t->source_edits = edits;
        t->source_count = count;
    } else {
        t->edits = edits;
        t->edit_count = count;
    }
    for (int i = 0; i < count; i++) {
        Mark m = panel->cells[i];
        int at = column_index(panel, m.row, m.col);
        if (at < 0 || (!source && panel->page->rows[m.row].cells[at].representation))
            return 0;
        if (!i || panel->cells[i - 1].row != m.row) {
            int index = (*total)++;
            columns[index] = at;
            rows[index] = panel->page->rows[m.row];
            rows[index].edits = edits + i + (source ? 0 : index);
            rows[index].edit_count = 0;
        }
        LmxRow *r = &rows[*total - 1];
        LmxEdit *e = r->edits + r->edit_count++;
        e->column = at;
        e->value.type = SQLITE_NULL; /* F6 clears after a move, F8 clears in place. */
        if (!i) t->marked_column = r->names[at];
        else if (strcmp(t->marked_column, r->names[at])) t->marked_column = "(multiple columns)";
    }
    return 1;
}

static int prepare(Nav *n, Nav *peer, int op, int row, int col, int as_null, int async)
{
    /* Both F8 and Delete arrive as a delete request. Decide here, before
       collecting any rows, so invalid marks can never fall back to DELETE. */
    if (op == LMX_ROWS_DELETE && n->cell_count) op = LMX_CELLS_CLEAR;
    int clearing = op == LMX_CELLS_CLEAR;
    Nav *target = op == LMX_ROWS_EDIT || op == LMX_ROWS_DELETE || clearing ? n : peer;
    n->cell = op == LMX_CELL_MOVE || op == LMX_CELL_COPY;
    if (clearing && !n->cell_count) return error(n, "Mark cells to clear");
    /* Enter + Insert returns to the grid. Explicit source marks still
       select a cell transfer, even if the cursor has since moved. */
    if (n->cell_count && op == LMX_ROWS_COPY) op = LMX_CELL_COPY;
    if (n->cell_count && op == LMX_ROWS_MOVE) op = LMX_CELL_MOVE;
    LmxPage *s = n->page, *d;
    if (s && s->command) return error(n, "Query result is read-only");
    if (n->plan || n->next || n->owner || !s || !s->table || row < 0 || row >= lmnav_count(n))
        return error(n, "Select a row");
    if (!target || target->next || target->owner || !(d = target->page) ||
        !d->table || d->command || !d->q.depth)
        return error(n, "Open a table or collection in the destination");
    int src = column_index(n, row, col);
    int cell = op == LMX_CELL_MOVE || op == LMX_CELL_COPY;
    if (cell && n->cell_count && target->cell_count)
        return error(n, "Mark individual cells on one side only");
    if ((cell || clearing) && n->cell_count && lmnav_marked(n))
        return error(n, "Choose either source rows or individual cells");
    if (cell && target->cell_count && lmnav_marked(target))
        return error(n, "Choose either destination rows or individual cells");
    if (src < 0 && op == LMX_ROWS_EDIT) return error(n, "Missing source field");
    LmxTransfer *t = calloc(1, sizeof *t);
    if (!t) return error(n, "Out of memory");
    t->from = s;
    t->to = d;
    t->action = op;
    if ((cell || clearing) && n->cell_count) {
        if (!collect_cells(n, t, 1)) {
            lmdb_dispose_transfer(t);
            return error(n, "Cannot read marked source cells");
        }
    } else {
        int marked = op != LMX_ROWS_EDIT && lmnav_marked(n);
        for (int i = 0; i < lmnav_count(n); ++i) {
            if (marked ? !n->marks[i] : i != row) continue;
            int field = column_index(n, i, col);
            if (cell && field < 0) { free(t); return error(n, "Missing source field"); }
            t->src_columns[t->count] = field;
            t->selected[t->count++] = s->rows[i];
        }
    }
    t->column = t->src_columns[0];
    if (cell && target->cell_count) {
        if (t->count > 1 && t->count != target->cell_count) {
            free(t);
            return error(n, "Mark one source or the same number of cells on each side");
        }
        if (!collect_cells(target, t, 0)) {
            lmdb_dispose_transfer(t);
            return error(n, "Missing or non-editable destination cell");
        }
        t->dest_column = t->dst_columns[0];
    } else if (cell) {
        for (int i = 0; i < lmnav_count(target); ++i)
            if (target->marks[i]) t->recipients[t->targets++] = d->rows[i];
        if (t->targets && t->count > 1 && t->count != t->targets) {
            lmdb_dispose_transfer(t);
            return error(n, "Mark one source or the same number of rows on each side");
        }
    }
    if (op == LMX_ROWS_EDIT) {
        LmxCell *old = &s->rows[row].cells[src];
        if (old->representation || old->type == SQLITE_BLOB ||
            !lmdb_parse(&t->value, as_null ? SQLITE_NULL :
                        old->type == SQLITE_NULL ? SQLITE_TEXT : old->type, n->input)) {
            free(t);
            return error(n, "Invalid value for the original type");
        }
    }
    n->note[0] = 0;
    n->source = row;
    n->column = col;
    n->target = target;
    target->owner = n;
    n->plan = t;
    n->cancelled = 0;
    return run_write(n, async);
}

int lmnav_begin(void *n, void *peer, int action, int row, int col, int as_null)
{
    return prepare(n, peer, action, row, col, as_null, 1);
}

int lmnav_prepare(void *n, void *peer, int action, int row, int col, int as_null)
{
    return prepare(n, peer, action, row, col, as_null, 0);
}

int lmnav_retry_cell(void *handle) { return ((Nav *)handle)->cell; }
char *lmnav_notice(void *handle) { return ((Nav *)handle)->note; }
char *lmnav_question(void *handle) { return ((Nav *)handle)->question; }

char *lmnav_decision(void *handle)
{
    LmxTransfer *t = ((Nav *)handle)->plan;
    if (t && t->action == LMX_CELLS_CLEAR) return "Y Set to NULL, keep rows   N / Esc Cancel";
    if (t && (t->action == LMX_ROWS_MOVE || t->action == LMX_CELL_MOVE)) {
        if (!t->from->session.base || !t->to->session.base)
            return t->action == LMX_CELL_MOVE ?
                   "Y Copy then set source to NULL (two commits)   N / Esc Cancel" :
                   "Y Copy then delete source (two commits)   N / Esc Cancel";
        return t->action == LMX_CELL_MOVE ? "Y Move and set source to NULL   N / Esc Cancel" :
                                           "Y Move and delete source rows   N / Esc Cancel";
    }
    return "Y Confirm    N / Esc Cancel";
}

static int decide(Nav *n, int accept, int async, int approved)
{
    if (!n->plan || n->next) return 0;
    if (!accept) { drop_write(n); return error(n, "Cancelled"); }
    if (!approved && lmnav_write_system(n,NULL,0)) {
        drop_write(n);
        return error(n,"Root confirmation required");
    }
    n->plan->apply = 1;
    return run_write(n, async);
}

int lmnav_confirm(void *n, int accept) { return decide(n, accept, 1, 0); }
int lmnav_apply(void *n, int accept) { return decide(n, accept, 0, 0); }
int lmnav_confirm_root(void *n) { return decide(n,1,1,1); }
