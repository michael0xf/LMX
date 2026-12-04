import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read().decode('utf-8')
rows = b.split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
fixed = 0
out = []
UPD = {
 G+'marks_chain_code.lm3': 'Испр. по -69: объявления в ТЕЛЕ main после int: k 0 (место объявления — предмет теста); форму записал sonnet, опубликовал.',
 G+'marks_chain_data.lm3': 'Испр. по -69: у пары _data объявления в DATA; у _code — в теле main (место — предмет). Форму записал sonnet.',
 G+'marks_const_code.lm3': 'Испр. по -69: пять форм const в ТЕЛЕ main после int: k 0 (место объявления — предмет); sonnet исправил файл и опубликовал; значения прежние (12345678).',
 G+'marks_const_write_code.lm3': 'Испр. по -69: const-объявление в теле main (место — предмет); sonnet исправил файл и контроль; отказ 4 и контроль (seen 1) прежние.',
 G+'marks_immutable_code.lm3': 'Испр. по -69: пять форм immutable в теле main после int: k 0 (место — предмет); sonnet исправил; значения прежние (12345678).',
 G+'marks_independent_code.lm3': 'Испр. по -69: пять форм independent в теле main (место — предмет); sonnet исправил; значения прежние (12345678).',
 G+'marks_code_dynamic_public.lm3': 'Испр. по -69: имена a/b в теле main после int: k 0 (место объявления — предмет: в _code они в КОДЕ, в _data — в данных); sonnet исправил; значения прежние (12).',
 G+'marks_code_dynamic_read.lm3': 'Испр. по -69: помеченные объявления в теле main (место — предмет); sonnet исправил; значения прежние (1234567).',
}
for r in rows:
    p = r.split(chr(9))
    if len(p) == 10 and p[0] in UPD:
        p[9] = p[9] + ' ' + UPD[p[0]]
        r = chr(9).join(p)
        fixed += 1
    out.append(r)
text = NL.join(out)
if not text.endswith(NL):
    text += NL
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(text)
print('cards updated per -69:', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE')
print('cards.tsv', hashlib.sha256(b2).hexdigest())
