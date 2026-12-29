#ifndef NC_PORT_IDE_VIEW_H
#define NC_PORT_IDE_VIEW_H
/* The IDE's local view of one interpreter. The current report owns the
   text of every row. A request always refers to the observed activation,
   never to a variable found by searching the program text. */
#include <port_ide_numbers.h>
#ifdef _WIN32
#include <port_console.h>
#else
/* Also available to standalone tests built without the X/Open macros. */
extern int wcwidth(wchar_t);
#endif

typedef struct {
    unsigned long long call;
    char *name, *type, *raw, *step;
    /* A call header has no type. A place with no value has an empty raw. */
    int editable;
} NcViewRow;
typedef struct {
    char *text;
    NcViewRow *rows;
    int count, capacity;
    unsigned long long stand;
} NcViewReport;
static struct {
    NcViewReport report;
    int selected, editing, replace, keep_note;
    int pending, undo, undoing; /* one-based row references; zero is absent */
    char input[128], proposed[128], former[128], written[128];
    char title[384], note[768], line[1024], request[16384];
} nc_view;

static void nc_view_free(NcViewReport *r) {
    int i;
    for (i=0; i<r->count; ++i) free(r->rows[i].step);
    free(r->rows);
    free(r->text);
    memset(r,0,sizeof(*r));
}
static void nc_view_reset(void) {
    nc_view_free(&nc_view.report);
    memset(&nc_view,0,sizeof(nc_view));
}
static int nc_view_count(void) { return nc_view.report.count; }
static int nc_view_selected(void) { return nc_view.selected; }
static int nc_view_editing(void) { return nc_view.editing != 0; }
static char *nc_view_headline(void) { return *nc_view.title ? nc_view.title : "Debugger idle"; }
static NcViewRow *nc_view_row(int i) {
    return i >= 0 && i < nc_view_count() ? &nc_view.report.rows[i] : NULL;
}
static char *nc_view_line(int i) {
    NcViewRow *r = nc_view_row(i);
    if (!r) return "";
    if (!r->type) {
        snprintf(nc_view.line,sizeof(nc_view.line),"#%llu  %s  [%s]",
                 r->call,*r->name ? r->name : "R0",r->raw);
    } else {
        snprintf(nc_view.line,sizeof(nc_view.line),"  %s :%s  %s%s",r->name,r->type,
                 *r->raw ? r->raw : "(no value)",*r->raw && !r->editable ? "  (read only)" : "");
    }
    return nc_view.line;
}
/* Same display cells as NcConsole.span. x is relative to the first
   column passed to NcConsole.line.put, independent of the active panel. */
static int nc_view_cells(const char *s) {
    mbstate_t state = {0};
    int cells = 0;
    while (*s) {
#ifdef _WIN32
        NcRune rune;
        size_t n = nc_decode(&rune,s,4,&state);
        int width = n && n <= 4 ? nc_width(rune) : -1;
#else
        wchar_t rune;
        size_t n = mbrtowc(&rune,s,4,&state);
        int width = n && n <= 4 ? wcwidth(rune) : -1;
#endif
        if (!n || n > 4) {
            memset(&state,0,sizeof(state));
            n = 1;
        }
        cells += width < 0 ? 1 : width;
        s += n;
    }
    return cells;
}
static int nc_view_hit(int i, int x) {
    NcViewRow *r = nc_view_row(i);
    if (!r || !r->editable || x < 0) return 0;
    /* "  name :type  value". Types and numeric spellings, including
       the Writer's quoted char escapes, are ASCII. */
    size_t prefix = 6 + strlen(r->name) + strlen(r->type);
    if (prefix >= sizeof(nc_view.line)-1) return 0;
    int at = x - (6 + nc_view_cells(r->name) + (int)strlen(r->type));
    return at >= 0 && (size_t)at < strlen(r->raw) &&
           prefix + (size_t)at < sizeof(nc_view.line)-1;
}
static char *nc_view_note(void) {
    NcViewRow *r = nc_view_row(nc_view.selected);
    if (nc_view.editing && r) {
        snprintf(nc_view.note,sizeof(nc_view.note),"%s: %s%s%s   Enter OK   Esc Cancel",
                 nc_view.editing == 1 ? "Value" : "Step",nc_view.replace ? "[" : "",
                 nc_view.input,nc_view.replace ? "]" : "_");
    }
    if (!*nc_view.note && r) {
        if (r->editable)
            snprintf(nc_view.note,sizeof(nc_view.note),"+/- Wheel   I Step %s   Enter Value   ^Z Undo",
                     r->step ? r->step : "1");
        else return !r->type ? "Select a numeric value" :
                    *r->raw ? "Read only" : "No value at this position";
    }
    return nc_view.note;
}
static void nc_view_select(int i) {
    if (i >= nc_view_count()) i = nc_view_count()-1;
    if (i < 0) i = 0;
    if (i != nc_view.selected) {
        nc_view.selected = i;
        nc_view.editing = nc_view.keep_note = 0;
        nc_view.note[0] = 0;
    }
}

static char *nc_view_trim(char *s) {
    size_t len;
    s += strspn(s," \t\n\r");
    len = strlen(s);
    while (len && strchr(" \t\n\r",s[len-1])) s[--len] = 0;
    return s;
}
/* NcApi.output.quoted emits escaped quotes, slashes and three octal
   digits. Decode only the outer layer; a char such as '\\' stays quoted. */
static int nc_view_unquote(char *s) {
    char *to = s;
    if (*s++ != '"') return 0;
    while (*s && *s != '"') {
        unsigned c = (unsigned char)*s++;
        if (c == '\\') {
            c = (unsigned char)*s++;
            if (c >= '0' && c <= '7') {
                if (s[0]<'0' || s[0]>'7' || s[1]<'0' || s[1]>'7') return 0;
                c = (c-'0')*64 + (s[0]-'0')*8 + (s[1]-'0');
                s += 2;
                if (!c || c > 255) return 0;
            } else if (c == 'n') c = '\n';
            else if (c == 'r') c = '\r';
            else if (c == 't') c = '\t';
            else if (c != '"' && c != '\\') return 0;
        }
        *to++ = (char)c;
    }
    if (*s != '"' || *nc_view_trim(s+1)) return 0;
    *to = 0;
    return 1;
}
static char *nc_view_field(char **cursor, const char *field) {
    char *s = *cursor;
    size_t len = strlen(field);
    if (!s) return NULL;
    s += strspn(s," \t\r\n");
    if (strncmp(s,field,len) || s[len]!=':') return NULL;
    s += len+1;
    *cursor = strchr(s,'\n');
    if (*cursor) *(*cursor)++ = 0;
    return nc_view_trim(s);
}
static unsigned long long nc_view_id(const char *s) {
    unsigned long long id;
    return s && nc_num_digits(s,s+strlen(s),10,&id) ? id : 0;
}
/* Delimit the Writer's compact groups. Punctuation in a quoted value
   (in particular a comma written as a char) does not separate places. */
static char *nc_view_until(char *s, char separator) {
    int depth = 0;
    char quote = 0;
    for (; *s; ++s) {
        if (quote) {
            if (*s == '\\' && s[1]) ++s;
            else if (*s == quote) quote = 0;
        } else if (*s == '"' || *s == '\'') quote = *s;
        else if (!depth && *s == separator) break;
        else if (*s == '(' || *s == '[') ++depth;
        else if (*s == ')' || *s == ']') {
            if (!depth) return NULL;
            --depth;
        }
    }
    return quote || depth ? NULL : s;
}
static char *nc_view_group(char **cursor, const char *name) {
    char *s = *cursor, *end;
    size_t len = strlen(name);
    s += strspn(s," \n\t\r,");
    if (strncmp(s,name,len) || s[len] != '(') return NULL;
    s += len+1;
    end = nc_view_until(s,')');
    if (!end || !*end) return NULL;
    *end = 0;
    *cursor = end+1;
    return nc_view_trim(s);
}
static NcViewRow *nc_view_append(NcViewReport *r, unsigned long long call) {
    if (r->count == r->capacity) {
        int cap = r->capacity ? r->capacity * 2 : 16;
        NcViewRow *rows = realloc(r->rows, (size_t)cap * sizeof(*rows));
        if (!rows) return NULL;
        r->rows = rows;
        r->capacity = cap;
    }
    NcViewRow *row = &r->rows[r->count++];
    memset(row,0,sizeof(*row));
    row->call = call;
    return row;
}
static int nc_view_places(NcViewReport *r, unsigned long long id, char *s) {
    while (*s) {
        char *end = nc_view_until(s,',');
        if (!end) return 0;
        if (*end) *end++ = 0;
        char *colon = strchr(s,':');
        if (!colon) return 0;
        *colon = 0;
        NcViewRow *row = nc_view_append(r,id);
        if (!row) return 0;
        row->name = nc_view_trim(s);
        row->type = nc_view_trim(colon+1);
        char *raw = row->type + strcspn(row->type," \t\r\n");
        if (*raw) *raw++ = 0;
        row->raw = nc_view_trim(raw);
        if (!*row->name || !*row->type) return 0;
        NcEditNumber n;
        row->editable = !strpbrk(row->name," \t\r\n\"\\{") &&
                        nc_num_parse(row->type,row->raw,&n);
        s = end;
    }
    return 1;
}
static int nc_view_calls(NcViewReport *r, char *s) {
    while (*s) {
        char *call = nc_view_group(&s,"call");
        if (!call) return 0;
        unsigned long long id = nc_view_id(nc_view_group(&call,"number"));
        if (!id) return 0;
        NcViewRow *row = nc_view_append(r,id);
        if (!row) return 0;
        row->name = nc_view_group(&call,"method");
        if (!row->name) return 0;
        row->raw = nc_view_group(&call,"at");
        if (!row->raw) row->raw = "";
        char *places = nc_view_group(&call,"places");
        if (places && !nc_view_places(r,id,places)) return 0;
        if (*nc_view_trim(call)) return 0;
        s += strspn(s," \t\r\n,");
    }
    return 1;
}

/* Retain identity across observations by activation, name and type, not
   by row number. A new invocation of the same method has a different id. */
static int nc_view_find(NcViewReport *r, NcViewRow *old) {
    int i;
    if (!old) return -1;
    for (i=0; i<r->count; ++i) {
        NcViewRow *row = &r->rows[i];
        if (row->call == old->call && !strcmp(row->name,old->name) &&
            (!row->type ? !old->type : old->type && !strcmp(row->type,old->type))) return i;
    }
    return -1;
}
static void nc_view_observe(NcViewReport *fresh) {
    int i, found;
    NcViewRow *selected = nc_view_row(nc_view.selected);
    int chosen = nc_view_find(fresh,selected);
    if (nc_view.report.stand != fresh->stand) nc_view.undo = nc_view.keep_note = 0;
    if (nc_view.undo) {
        found = nc_view_find(fresh,nc_view_row(nc_view.undo-1));
        nc_view.undo = found+1;
        if (found >= 0) {
            char seen[128];
            NcViewRow *row = &fresh->rows[found];
            nc_num_show(row->type,row->raw,seen,sizeof(seen));
            if (strcmp(seen,nc_view.written)) nc_view.undo = 0;
        }
    }
    for (i=0; i<nc_view_count(); ++i) {
        NcViewRow *old = nc_view_row(i);
        if (!old->step) continue;
        found = nc_view_find(fresh,old);
        if (found >= 0) {
            fresh->rows[found].step = old->step;
            old->step = NULL;
        }
    }
    /* On entry to a different call, follow the execution into that call.
       Otherwise preserve the selected place, even on a lower frame. */
    if (!selected || !selected->type || chosen < 0 ||
        (fresh->count && nc_view.report.count && fresh->rows[0].call != nc_view.report.rows[0].call)) {
        chosen = 0;
        for (i=1; i<fresh->count && fresh->rows[i].type; ++i)
            if (fresh->rows[i].editable) { chosen=i; break; }
    }
    nc_view_free(&nc_view.report);
    nc_view.report = *fresh;
    nc_view.selected = chosen < 0 ? 0 : chosen;
    nc_view.pending = nc_view.editing = 0;
    if (!nc_view.keep_note) nc_view.note[0] = 0;
    nc_view.keep_note = 0;
}

static int nc_view_error(const char *text) {
    nc_view.pending = nc_view.editing = nc_view.keep_note = 0;
    snprintf(nc_view.note,sizeof(nc_view.note),"%s",text);
    return -1;
}
static int nc_view_ack(unsigned long long stand, char *former, char *value) {
    NcViewRow *row = nc_view_row(nc_view.pending-1);
    if (!row || !row->editable || !value || stand != nc_view.report.stand)
        return nc_view_error("Unexpected debugger write reply");
    nc_num_show(row->type,former,nc_view.former,sizeof(nc_view.former));
    nc_num_show(row->type,value,nc_view.written,sizeof(nc_view.written));
    if (!*nc_view.former || !*nc_view.written)
        return nc_view_error("Unexpected debugger value");
    snprintf(nc_view.note,sizeof(nc_view.note),"%s: %s -> %s -> %s",
             row->name,nc_view.former,nc_view.proposed,nc_view.written);
    nc_view.undo = nc_view.undoing ? 0 : nc_view.pending;
    nc_view.keep_note = 1;
    nc_view.pending = nc_view.undoing = 0;
    return 3;
}

static int nc_view_accept(const char *reply) {
    if (!reply || !*reply || strlen(reply) >= 262144)
        return nc_view_error("Invalid debugger reply");
    NcViewReport fresh = {0};
    fresh.text = malloc(strlen(reply)+1);
    if (!fresh.text) return nc_view_error("No memory for debugger reply");
    char *p = strcpy(fresh.text,reply);
    const char *bad = "Invalid debugger reply";
    int result = -1;
    if (!nc_view_field(&p,"reply")) goto finish;
    char *status = nc_view_field(&p,"status");
    if (!status || !nc_view_unquote(status)) goto finish;
    if (!strcmp(status,"pending")) { result=0; goto finish; }
    if (strcmp(status,"ok")) { bad=status; goto finish; }
    p = nc_view_field(&p,"report");
    if (!p || !nc_view_unquote(p)) goto finish;
    char *outcome = nc_view_field(&p,"outcome");
    if (!outcome) goto finish;
    if (!strcmp(outcome,"standing")) {
        fresh.stand = nc_view_id(nc_view_field(&p,"stand"));
        if (!fresh.stand) goto finish;
        char *former = nc_view_field(&p,"former");
        if (former) {
            result = nc_view_ack(fresh.stand,former,nc_view_field(&p,"value"));
            free(fresh.text);
            return result;
        }
        char *position = nc_view_field(&p,"position");
        if (!p) goto finish;
        p += strspn(p," \t\r\n");
        if (strncmp(p,"calls:",6)) goto finish;
        if (!nc_view_calls(&fresh,nc_view_trim(p+6))) goto finish;
        snprintf(nc_view.title,sizeof(nc_view.title),"Paused #%llu%s%s",fresh.stand,
                 position ? "  Position " : "",position ? position : "");
        nc_view_observe(&fresh);
        return 1;
    }
    char *why = nc_view_field(&p,"diagnostic");
    if (why && *why=='"' && !nc_view_unquote(why)) goto finish;
    char *value = nc_view_field(&p,"value");
    if (!strcmp(outcome,"refused")) {
        if (value) nc_view.undo = 0;
        bad = why ? why : "Debugger request refused";
        goto finish;
    }
    if (!strcmp(outcome,"running")) result=2;
    else if (!strcmp(outcome,"finished") || !strcmp(outcome,"failed")) result=4;
    else goto finish;
    nc_view_reset();
    snprintf(nc_view.title,sizeof(nc_view.title),"%s%s%s",outcome,value ? "  " : "",value ? value : "");
    if (why) snprintf(nc_view.note,sizeof(nc_view.note),"%s",why);
finish:
    if (result < 0) nc_view_error(bad);
    nc_view_free(&fresh);
    return result;
}

static char *nc_view_write(int index, const char *seen, const char *value, int undo) {
    NcViewRow *r = nc_view_row(index);
    NcEditNumber n;
    char plain[128];
    if (!r || !r->editable || !nc_num_parse(NULL,value,&n)) {
        nc_view_error("Enter a number");
        return NULL;
    }
    nc_num_show(NULL,value,plain,sizeof(plain));
    char *comma = strchr(plain,',');
    if (comma) *comma='.';
    int size = snprintf(nc_view.request,sizeof(nc_view.request),
        "message:\n    op: \"debug\"\n    action: \"write\"\n    stand: %llu\n"
        "    call: %llu\n    place: \"%s\"\n    type: \"%s\"\n"
        "    seen: \"%s\"\n    value: \"%s\"\n\n",
        nc_view.report.stand,r->call,r->name,r->type,seen,plain);
    if (!*seen || !*plain || size < 0 || (size_t)size >= sizeof(nc_view.request)) {
        nc_view_error("Cannot encode debugger write");
        return NULL;
    }
    nc_view.pending = index+1;
    nc_view.undoing = undo;
    strcpy(nc_view.proposed,plain);
    return nc_view.request;
}

static char *nc_view_key(int k, const char *text) {
    NcViewRow *r = nc_view_row(nc_view.selected);
    if (k == 2000 && text && text[0] && !text[1]) k=(unsigned char)text[0];
    if (k == 27) {
        nc_view.editing = nc_view.keep_note = 0;
        *nc_view.note = 0;
        return NULL;
    }
    if (nc_view.pending) return NULL;
    *nc_view.note = 0;
    nc_view.keep_note = 0;
    if (k == 26 && !nc_view.editing) {
        if (!nc_view.undo) { nc_view_error("No current value to undo"); return NULL; }
        return nc_view_write(nc_view.undo-1,nc_view.written,nc_view.former,1);
    }
    if (!r || !r->editable) return NULL;
    char seen[128], next[128];
    nc_num_show(r->type,r->raw,seen,sizeof(seen));
    if (nc_view.editing) {
        size_t len = strlen(nc_view.input);
        if (k == 13) {
            int step = nc_view.editing == 2;
            nc_view.editing = 0;
            if (!step) return nc_view_write(nc_view.selected,seen,nc_view.input,0);
            if (!nc_num_step(nc_view.input)) {
                nc_view_error("Step must be positive");
                return NULL;
            }
            char *copy = malloc(len+1);
            if (!copy) { nc_view_error("Cannot save step"); return NULL; }
            free(r->step);
            r->step = strcpy(copy,nc_view.input);
        } else if (k == 8) {
            if (len) nc_view.input[nc_view.replace ? 0 : len-1] = 0;
            nc_view.replace = 0;
        } else if (k > 0 && k < 128 && strchr("0123456789+-,.eE",k)) {
            if (nc_view.replace) len=0;
            nc_view.replace = 0;
            if (len+1 < sizeof(nc_view.input)) {
                nc_view.input[len]=(char)k;
                nc_view.input[len+1]=0;
            }
        }
        return NULL;
    }
    if (k == 13 || k == 'i' || k == 'I') {
        nc_view.editing = k == 13 ? 1 : 2;
        nc_view.replace = 1;
        strcpy(nc_view.input,k == 13 ? seen : r->step ? r->step : "1");
    } else if (k == 1203 || k == 1204 || k == '+' || k == '-') {
        int direction = (k == '+' || k == 1203) ? 1 : -1;
        if (!nc_num_shift(r->type,r->raw,r->step ? r->step : "1",direction,next,sizeof(next))) {
            nc_view_error("Step outside numeric range");
            return NULL;
        }
        return nc_view_write(nc_view.selected,seen,next,0);
    }
    return NULL;
}

/* A place belongs to the nearest preceding call. Only jump to a source
   line when the spelling of the statement identifies it unambiguously. */
static int nc_view_frame(void) {
    int i = nc_view_selected();
    while (i > 0 && nc_view.report.rows[i].type) --i;
    return nc_view_count() ? i : -1;
}
static char *nc_view_method(int i) { return nc_view.report.rows[i].name; }
static char *nc_view_position(int i) { return nc_view.report.rows[i].raw; }
static int nc_view_source(const char *source, char *statement) {
    int row = 0, match = -1;
    if (!source || !statement) return -1;
    statement[strcspn(statement,"\r\n")] = 0;
    size_t size = strlen(statement);
    if (!size) return -1;
    while (*source) {
        size_t n = strcspn(source,"\r\n");
        const char *p = source + strspn(source," \t"), *end = source+n;
        while (end > p && (end[-1] == ' ' || end[-1] == '\t')) --end;
        if ((size_t)(end-p) == size && !memcmp(p,statement,size)) {
            if (match != -1) return -1;
            match = row;
        }
        source += n;
        if (*source == '\r') ++source;
        if (*source == '\n') ++source;
        ++row;
    }
    return match;
}
#endif
