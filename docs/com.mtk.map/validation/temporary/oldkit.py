# TEMPORARY — сборочный адаптер только для сохранённого комплекта Mixa.
"""Lower the small L1 subset of four original units on Linux without Wine.

This deliberately reads the old files at build time. It contains no port of
the selection, traversal, copy or expression grammar. Only the Linux platform
seam and the ABI of the test process are supplied here.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'dev/mixa_sandbox/lmx_commander'
UNITS = ['selection', 'selection_walk', 'copy', 'calculator_syntax']


def typ(t):
    t = re.sub(r'const: @\((\w+)\)', r'const \1 *', t)
    return re.sub(r'(@+): (\w+)', lambda m: m[2] + ' ' + '*' * len(m[1]), t)


def decl(s):
    s = s.replace('(@: void)', 'void*').replace('@: @(char)', '@@: char')
    if s.startswith('[]: '):
        t, name, count = s[4:].split()
        return f'{t} {name}[{count}]'
    if s.startswith('const: @('):
        t, name = s[9:-1].split()
        return f'const {t} *{name}'
    t, name = s.rsplit(' ', 1)
    return typ(t.removesuffix(':').replace("const: ", "const ")) + ' ' + name


def signature(s):
    s = s.replace('@: @(char)', '@@: char')
    name, args, ret = re.fullmatch(r'\w+: (\w+) \((.*?)\)(?: (.*))?', s).groups()
    args = ', '.join(decl(a) for a in args.split('; ') if a) or 'void'
    if s.startswith('fnptr:'):
        name = '(*' + name + ')'
    return f'{typ(ret or "void")} {name}({args})'


def headers(path):
    mode = ''
    for line in path.read_text().splitlines():
        s = line.strip()
        if not s or s.startswith(('#', 'include:', 'predef:')):
            continue
        if s.startswith('define:'):
            yield '#define ' + s[8:]
        elif s.startswith('fnptr:'):
            yield 'typedef ' + signature(s) + ';'
        elif s.startswith(('enum:', 'struct:', 'prototype:')):
            mode = s.split(':')[0]
            if mode == 'struct':
                yield 'typedef struct {'
        elif s.startswith('end:'):
            if mode == 'struct':
                yield '} ' + s[5:] + ';'
            mode = ''
        elif mode == 'struct':
            yield decl(s) + ';'
        elif mode == 'enum':
            yield '#define ' + s.replace(':', '')
        elif mode != 'prototype':
            raise ValueError((path, line))


def expression(s):
    def lower(part):
        part = typ(part.replace('cast: ', '').replace('c.', '').replace('@ ', '&'))
        return re.sub(r'(?<![!<>=])=(?!=)', '==', part).replace('\\', '->')
    # The old walker and copier join with a Win32 directory separator.
    s = s.replace(r'"%s\\%s"', '"%s/%s"')
    return ''.join(p if p.startswith('"') else lower(p)
                   for p in re.split(r'("(?:\\.|[^"\\])*")', s))


def unit(path):
    depth = 0
    lines = [line.rstrip() for line in path.read_text().splitlines()
             if line.strip() and not line.strip().startswith(
                 ('#', '---', 'predef:', 'include:', 'prototype:', 'end:'))]
    for index, line in enumerate(lines):
        s = line.strip()
        if 'selftest' in path.name:
            if s.startswith('c.snprintf(cmd,'):
                if 'cmd /c mkdir ' in s:
                    yield 'mixa_dir_mkdir(' + s.rsplit(', ', 1)[1] + ';'
                elif 'cmd /c rmdir ' not in s:
                    raise ValueError(s)
                continue
            if s == 'c.system(cmd)':
                continue
            s = s.replace('\\\\', '/')
        level = (len(line) - len(line.lstrip())) // 4
        if s.startswith(('fn:', 'sub:')) or (not level and not s.startswith('return:')):
            level = 0
        else:
            level = max(1, level)
        while depth > level:
            yield '}'
            depth -= 1
        if s.startswith(('fn:', 'sub:')):
            prototype = index + 1 == len(lines) or lines[index + 1].strip().startswith(('fn:', 'sub:'))
            yield signature(s) + (';' if prototype else ' {')
            depth = int(not prototype)
        elif s.startswith('define:'):
            yield '#define ' + s[8:]
        elif s.startswith(('if:', 'while:', 'else:')):
            word, _, condition = s.partition(':')
            yield word + (' (' + expression(condition) + ')' if condition else '') + ' {'
            depth += 1
        elif s.startswith('return:'):
            yield 'return ' + expression(s[7:]) + ';'
        elif re.match(r'^(?:@+:|const:|int:|size_t:|Mixa\w+:|\[\]:)', s):
            yield decl(s) + ';'
        elif re.match(r'^[\w\\\[\]+ -]+: ', s):
            left, right = s.split(': ', 1)
            yield expression(left) + ' = ' + expression(right) + ';'
        else:
            yield expression(s) + ';'
    yield from ['}'] * depth


# The Win32 file/dir providers are replaced at their original function boundary.
# Only private fixtures are reachable in the temporary window. No symlinks,
# device files, in-place updates, or overwriting an existing output.
LINUX = r"""
typedef struct { struct dirent **list; int n,pos,fd; } MixaDir;
typedef int MixaFio;
int mixa_dir_list_open(MixaDir **d, const char *p) {
    *d=calloc(1,sizeof(MixaDir));
    if (!*d) return MIXA_DIR_ERR_NOMEM;
    (*d)->fd=open(p,O_DIRECTORY|O_RDONLY|O_NOFOLLOW);
    if ((*d)->fd>=0) {
        (*d)->n=scandir(p,&(*d)->list,NULL,alphasort);
        if ((*d)->n>=0) return 0;
        close((*d)->fd);
    }
    free(*d);return MIXA_DIR_ERR_IO;
}
void mixa_dir_list_close(MixaDir *d) {
    for (int i=0;i<d->n;i++) free(d->list[i]);
    free(d->list); close(d->fd); free(d);
}
int mixa_stat_at(int dir, const char *p, MixaDirEntry *out) {
    struct stat st;
    if (fstatat(dir,p,&st,AT_SYMLINK_NOFOLLOW))
        return errno==ENOENT ? MIXA_DIR_ERR_MISSING : MIXA_DIR_ERR_IO;
    if (!S_ISDIR(st.st_mode) && !S_ISREG(st.st_mode)) return MIXA_DIR_ERR_IO;
    out->is_dir = S_ISDIR(st.st_mode);
    return 0;
}
int mixa_dir_stat(const char *p,MixaDirEntry *out) { return mixa_stat_at(AT_FDCWD,p,out); }
int mixa_dir_list_next(MixaDir *d, MixaDirEntry *out) {
    for (;;) {
        if(d->pos==d->n) return MIXA_DIR_END;
        struct dirent *e=d->list[d->pos++];
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        if (strlen(e->d_name)>=sizeof out->name || strchr(e->d_name,92)) return MIXA_DIR_ERR_IO;
        strcpy(out->name,e->d_name);
        return mixa_stat_at(d->fd,out->name,out);
    }
}
int mixa_dir_entry_is_dir(const MixaDirEntry *e) { return e->is_dir; }
const char *mixa_dir_entry_name(const MixaDirEntry *e) { return e->name; }
int mixa_dir_mkdir(const char *p) { return mkdir(p,0700) ? MIXA_DIR_ERR_IO : 0; }
int mixa_dir_remove(const char *p) { return unlink(p); }
int fio(int **out, const char *p, int flags) {
    int *fd=malloc(sizeof *fd);
    if(!fd) return MIXA_FIO_ERR_NOMEM;
    *fd=open(p,flags|O_NOFOLLOW,0600);
    if(*fd>=0){*out=fd;return 0;}
    int err=errno;
    free(fd);
    return err==EEXIST?MIXA_FIO_ERR_EXISTS:err==ENOENT?MIXA_FIO_ERR_MISSING:MIXA_FIO_ERR_IO;
}
int mixa_fio_open_read(int **out,const char *p) {return fio(out,p,O_RDONLY);}
int mixa_fio_open_write_new(int **out,const char *p){return fio(out,p,O_WRONLY|O_CREAT|O_EXCL);}
void mixa_fio_close(int *fd){close(*fd);free(fd);}
int mixa_fio_read(int *fd,void *buf,size_t cap,size_t *n,const MixaFioFaultVTable *f,size_t done){
    if(f && f->on_read && f->on_read(f->ctx,done)) return MIXA_FIO_ERR_IO;
    ssize_t r=read(*fd,buf,cap);
    if(r<0) return MIXA_FIO_ERR_IO;
    *n=r;return 0;
}
int mixa_fio_write(int *fd,const void *buf,size_t len,const MixaFioFaultVTable *f,size_t done){
    if(f && f->on_write && f->on_write(f->ctx,done)) return MIXA_FIO_ERR_IO;
    return write(*fd,buf,len)==(ssize_t)len?0:MIXA_FIO_ERR_IO;
}
"""


def build(folder):
    folder.mkdir(exist_ok=True, parents=True)
    source = folder / 'november.h'
    with source.open('w') as target:
        print('#pragma once',file=target)
        for name in ['stdlib.h', 'stdio.h', 'string.h', 'errno.h', 'sys/stat.h',
                     'fcntl.h', 'unistd.h', 'dirent.h']:
            print('#include <' + name + '>', file=target)
        for name in ['dir', 'fileio'] + UNITS:
            print(*headers(SOURCE / f'mixa_{name}.h.lm1'), sep='\n', file=target)
        print(LINUX, file=target)
        for name in UNITS:
            print(*unit(SOURCE / f'mixa_{name}.lm1'), sep='\n', file=target)
    flags = ['gcc', '-std=gnu11', '-fPIC', '-Werror', '-O1']
    with source.open("a") as target:
        print("""
#define mixa_op_offset(t,i) ((t)[i].offset)
#define mixa_op_size(t,i) ((t)[i].length)
#define mixa_count(s) ((s)->selected_count)
#define mixa_path(s,i) ((s)->selected[i])
#define mixa_exc_count(s) ((s)->exc_count)
#define mixa_exc_path(s,i) ((s)->exc_paths[i])
#define mixa_exc_from(s,i) ((s)->exc_from[i])
""", file=target)
    for name in UNITS:
        case = folder / (name + '_selftest.c')
        case.write_text('#include "november.h"\n' + '\n'.join(unit(SOURCE / 'tests' / f'mixa_{name}_selftest.lm1')))
        binary = folder / (name + '_selftest')
        subprocess.run(flags + [case, '-o', binary], check=True)
        with tempfile.TemporaryDirectory() as cwd:
            subprocess.run([binary.resolve(), cwd], check=True, cwd=cwd)

    # The stock fixture reaches a directory before the first leaf. Force
    # the other ordering with just one leaf and the original event sink.
    extra = folder / 'cancel_after_write.c'
    extra.write_text(r"""
#include <assert.h>
#define main original_copy_test
#include "copy_selftest.c"
#undef main
int main(void){
    MixaSelection s={0};
    assert(mixa_selection_init(&s)==0);
    assert(!mkdir("source",0700) && !mkdir("dest",0700));
    t_touch("source/one","written");
    assert(!mixa_selection_select(&s,"source"));
    t_reset();
    g_fail_at_call=2;
    g_fail_status=MIXA_SEL_WALK_STOP;
    assert(mixa_copy_run(&s,"dest",t_sink(),0)==MIXA_COPY_CANCELLED);
    assert(t_exists("dest/source/one") && mixa_selection_query(&s,"source"));
    t_touch("source/one","replacement");
    t_reset();
    assert(mixa_copy_run(&s,"dest",t_sink(),0)==MIXA_COPY_OK);
    char buf[32];
    assert(t_read_all("dest/source/one",buf,sizeof buf)==7 && !strcmp(buf,"written"));
    assert(t_count("F:one:104|")==1 && mixa_selection_query(&s,"source"));
    mixa_selection_release(&s);
    puts("cancel after write, conflict on retry, original output and selection retained OK");
    return 0;
}
""")
    binary = folder / 'cancel_after_write'
    subprocess.run(flags + [extra, '-o', binary], check=True)
    with tempfile.TemporaryDirectory() as cwd:
        subprocess.run([binary.resolve()], check=True, cwd=cwd)


if __name__ == '__main__':
    build(Path(sys.argv[1]))
