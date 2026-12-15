import io
NL = chr(10)
NOTE = 'Причина «машинный вход 7» снята поправками -40/-41 (число строки — ожидаемый код, не вход): файл переводится по общим правилам, прогон base-first (база — ответ прежнего файла), в очереди после спринта.'
upd = {
 'head_index_old.lm2': NOTE,
 'head_index_typed.lm2': NOTE,
 'held_structure_places.lm2': NOTE,
 'immutable_formal.lm2': NOTE,
 'immutable_formal_cell.lm2': NOTE,
 'immutable_reached_write.lm2': NOTE,
 'index_checked_access.lm2': NOTE,
 'index_numeric_receive.lm2': NOTE,
 'index_numeric_unavailable.lm2': NOTE,
}
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '13':
        name = p[0].split('/')[-1]
        if name in upd:
            p[9] = upd[name]
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
import hashlib
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
