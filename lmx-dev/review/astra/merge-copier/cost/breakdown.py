"""Partition an r8 trial into disjoint costs using its executed call tree."""
import array
import collections
import json
import pathlib
import re

root=pathlib.Path('.')
meta=json.load(open('blocks.json'))
for row in meta:row[0]=re.sub(r'_[a-f0-9]{16}$','',row[0].removeprefix('l_'))
def trace(n):
    with open(str(n)+'.bin','rb') as f:
        data=array.array('I')
        data.frombytes(f.read())
    stack=['MeterProbe_MeterProbe_run']
    call=collections.Counter()
    from_block=collections.Counter()
    counts=collections.Counter()
    samples=collections.Counter()
    for i in data:
        fn,w,first,last,line=meta[i]
        if first:
            stack.append(fn)
            call[tuple(stack)]+=1
        if not stack or stack[-1]!=fn:
            raise ValueError((i,fn,stack[-6:],last))
        key=tuple(stack)
        counts[key]+=w
        from_block[i]+=w
        samples[i]+=1
        if last.startswith('ret'):stack.pop()
    assert len(stack)==1
    log=(root/f'{n}.log').read_text()
    total,names=map(int,re.search(r'total=(\d+) names=(\d+)',log).groups())
    assert total==sum(counts.values()),(total,sum(counts.values()))
    return counts,call,from_block,samples,names


fill='Arrays_instance_run_fill'
batch='Arrays_instance_batch_repeat'
entry='GraphTransfer_instances_make'
commit='Checkpoint_arena_point_keep'
put='RowTable_arena_table_width_key_word_to_i'
parts=[i for i,row in enumerate(meta) if row[0]==fill]
assert len(parts)==40 and all(word in meta[parts[n]][3] for n,word in [
    (7,'Arena_arena_count_alignment_allocate'),(10,'Memory_destination_source_count_copy'),
    (12,'instance_extras_arrays'),(25,'RowTable_arena_table_width_key_word_to_i'),
    (32,'instance_extras_methods'),(39,'ret')]),'different GCC loop: inspect count.s'

# Numbers below are offsets in the loop's 40 GCC blocks. The call sites
# above identify the expected compiler layout. Abort on an incompatible build.
# Cost of a call goes to the caller's operation including all descendants.
def analyse(n):
    d,c,k,s,names=trace(n)
    def inside(*f):
        return sum(v for path,v in d.items() if all(word in path for word in f))
    def under(seq,prefix):
        return sum(v for path,v in d.items() if seq in path and path.index(seq)+1<len(path)
                   and path[path.index(seq)+1].startswith(prefix))
    def blocks(i,j):
        return sum(k[p] for p in parts[i:j])
    def invocations(seq,fn):
        return sum(v for path,v in c.items() if seq in path and path[-1].startswith(fn))
    total=sum(d.values())
    a={}
    a['resize']=total-inside(entry)
    a['first_merge']=inside('GraphTransfer_context_merge_merged')
    a['session']=inside(entry)-inside(batch)-inside(commit)-a['first_merge']
    a['allocate']=under(fill,'Arena_arena_count_alignment_allocate')+blocks(7,10)
    a['copy']=under(fill,'Memory_destination_source_count_copy')+blocks(10,11)
    a['fix']=blocks(15,22)
    a['publish']=blocks(11,15)+blocks(31,37)
    a['bind']=blocks(22,31)
    # put is also called under other routines. Only the batch loop belongs here.
    for label,prefix in [('journal','RowTable_arena_table_cell_word_to_int_wr'),
                         ('grow','RowTable_arena_table_width_to_int_grow'),
                         ('place','RowTable_table_width_key_to_size_t_place')]:
        a[label]=sum(v for path,v in d.items() if fill in path and put in path and
                     any(x.startswith(prefix) for x in path))
    a['row']=inside(fill,put)-a['journal']-a['grow']-a['place']
    # The name interval in count.py includes the cache refresh in batch_repeat.
    a['cache']=names-inside(fill,put)-a['bind']
    assert a['cache']==under(batch,'Names_arena_names_to_int_cached')+(3 if n>1 else 0)
    a['plan']=inside(batch)-sum(a[x] for x in ('allocate','copy','fix','publish','bind',
                                                'journal','grow','place','row','cache'))
    a['pages']=inside(commit,'Arena_arena_reindex')
    a['commit']=inside(commit)-a['pages']
    assert sum(a.values())==total
    copies=max(n-1,0)
    assert sum(v for p,v in c.items() if p[-2:]==(fill,'Arena_arena_count_alignment_allocate'))==copies
    assert sum(v for p,v in c.items() if p[-2:]==(fill,'Memory_destination_source_count_copy'))==copies
    assert invocations(fill,put)==2*copies
    assert invocations(fill,'RowTable_arena_table_cell_word_to_int_wr')==4*copies
    assert s[parts[16]]==3*copies
    print(n,'total',total,'names',names,'grow',invocations(fill,'RowTable_arena_table_width_to_int_grow'),
          'rehash',sum(v for p,v in c.items() if fill in p and 'RowTable_arena_table_width_to_int_grow' in p
                       and p[-1].startswith('Memory_destination_source_count_copy')),
          'reindex',invocations(commit,'Arena_arena_reindex'),
          'chunks',invocations(commit,'Arena_pages_chunk_enter'))
    assert all(v>=0 for v in a.values())
    return a

cases=[0,1,2,100,300,1000]
data={n:analyse(n) for n in cases}
lines=['operation\t'+'\t'.join(map(str,cases))+'\t1000-0']
for name in list(data[0])+['total']:
    values=[d[name] if name!='total' else sum(d.values()) for d in data.values()]
    lines.append(name+'\t'+'\t'.join(map(str,values+[values[-1]-values[0]])))
print('\n'.join(lines))
pathlib.Path('operations.tsv').write_text('\n'.join(lines)+'\n')
