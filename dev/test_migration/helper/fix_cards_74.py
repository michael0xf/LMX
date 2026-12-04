import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read().decode('utf-8')
rows = b.split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
UPD = {
 G+'call_args_from_call.lm3': ('Испр. по -74 (sonnet): я добавил запись Observed и перенёс after туда — Log.after остался 0 '
   'вместо 1 (моё «точные пины» проверяло новую запись, не все записи); прежний Log возвращён. ПРАВИЛО: новую запись '
   'наблюдения не добавлять, если у прежнего текста своя уже есть — писать в существующую.'),
 G+'call_code_from_call.lm3': ('Испр. по -74 (sonnet): то же — возвращён прежний Log (моя запись Observed уводила after); '
   'новую запись наблюдения не добавлять, если у прежнего текста своя есть.'),
 G+'call_in_fn.lm3': ('Испр. по -74 (sonnet): то же — возвращён прежний Log; правило: писать в существующую запись наблюдения.'),
 G+'call_computed_single_ambiguity.lm3': ('Испр. по -74 (sonnet): возвращён прежний Log (моя Observed уводила after); '
   'в контроле то же. Отказы и значения проверены sonnet.'),
 G+'call_old_triple_form_refused.lm3': ('Испр. по -74 (sonnet): я переписал форму на позиционную call(Args; Sum\\add; D); '
   'возвращена ПРЕЖНЯЯ тройная запись, контроль отличается только третьим операндом. Отказы и значения проверены sonnet.'),
}
fixed = 0
out = []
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
print('cards updated:', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
