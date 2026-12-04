import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
rows = b.decode('utf-8').split(NL)
out = []
fixed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '20' and p[0].endswith('declsel_b01.lm3'):
        p[5] = 'B'
        p[6] = '(история, в drafts/) Observed; FArea; FArea; MainArea'
        p[7] = 'правило 29/45 (история: свидетельство — выбор между двумя объявлениями)'
        note = ('ИСТОРИЯ по -61: строка свидетельствует ВЫБОР между двумя объявлениями одного имени по числу аргументов; '
                'по правилу 29 выбора нет — затеняет последнее. Совпадение 34 получено потому, что нужное объявление '
                'стоит вторым: назначение теста не сохраняется (как construction_path_ambiguous и '
                'declaration_site_overlap). Вся семья declsel: где свидетельство — выбор между объявлениями одного '
                'имени (по числу, виду, имени аргумента) — история без переписывания; A возможны только строки с '
                'одним объявлением (b03, b04, b05, b09 по их свидетельствам). Текст в drafts/.')
        p[9] = note
        r = chr(9).join(p)
        fixed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('b01 reclassified:', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
