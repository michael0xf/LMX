import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()
if not b.endswith(NL.encode('utf-8')):
    b += NL.encode('utf-8')
rows = b.decode('utf-8').split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
BASE_OK = 'БАЗА ЖИВА (run-3127): выход 0, граф после = .expected ТОЧНО.'
TR48 = 'Перевод (правило 48: помеченные объявления в DATA main_case, формы модификаторов сохранены)'
new_cards = [
(G+'marks_chain_code.lm3','7df5384b81f2741d000c92e3b07c49a7ceb53bb64a889fce41f401387695c5a4',R,G+'marks_chain_code.expected',F1,'A','Observed; main_case','цепь пометок на одном объявлении: поля получают все пометки цепи; сумма читается','20',
 BASE_OK+' '+TR48+' (run-3128): выход 0, seen 123 = pin ТОЧНО (private: const:; const: private:; independent: const: immutable:).'),
(G+'marks_chain_data.lm3','fe3e6d05178b8890e172b05bd50f6ed88b7c657af8ea4082ad6bcdb0c8fd49f7',R,G+'marks_chain_data.expected',F1,'A','Observed; main_case','цепь пометок на объявлениях в данных main; сумма читается','20',
 BASE_OK+' '+TR48+' (run-3128): выход 0, seen 123 = pin ТОЧНО.'),
(G+'marks_const_code.lm3','2bc5f8f7c403f7cb61a6341e7357774f7e1c19e2c6a0b494ce92f961d81391bc',R,G+'marks_const_code.expected',F1,'A','Observed; main_case','пять форм const (короткая, компактная, блок) на объявлениях кода','20',
 BASE_OK+' '+TR48+' (run-3128): выход 0, seen 12345678 = pin ТОЧНО.'),
(G+'marks_const_data.lm3','c5ce20743e72c631f4d7d93099efd2dad5ac124edeb14a6d05c9718024a1333c',R,G+'marks_const_data.expected',F1,'A','Observed; main_case','пять форм const на объявлениях данных main','20',
 BASE_OK+' '+TR48+' (run-3128): выход 0, seen 12345678 = pin ТОЧНО.'),
(G+'marks_const_supplied.lm3','82e3cdf18f6558b7039e41f94d073ee48c79672c58c0749800ca6cb85e4752fe',R,G+'marks_const_supplied.expected',F1,'A','Observed; Data (const-поля; Code); main_case','const-поля в Data; запуск по пути Data\\Code() над parent(Code) = Data','20',
 'БАЗА: прогон 3 (run-3127; прежний текст с call-записью). '+TR48+'; Data — область, запуск по пути Data\\Code() сохранён (run-3128): выход 0, seen 12345678 = pin ТОЧНО.'),
(G+'marks_const_write_code.lm3','c1a332f4598ecdcf8dfe63ebda4fac1fcd97c9313ab4e388aa26166425b6358a',R,G+'marks_const_write_code.expected',F1,'A','Observed; main_case','запись в const-поле отказывает; seen не пишется','20',
 'Негативный: БАЗА 4 (run-3127). Перевод (run-3129): отказ 4 = закреплённый. КОНТРОЛЬ (-55, run-3128): то же поле без const — выход 0, seen 1; отличается только пометкой.'),
(G+'marks_const_write_data.lm3','84f5dbcfcf9c2e6c0882beb11b3a23a90f1a4715baaecfda4bb2d1f500dc466f',R,G+'marks_const_write_data.expected',F1,'A','Observed; main_case','запись в const-поле данных отказывает; seen не пишется','20',
 'Негативный: БАЗА 4 (run-3127). Перевод (run-3129): отказ 4 = закреплённый. КОНТРОЛЬ (-55, run-3128): поле без const — выход 0, seen 1.'),
(G+'marks_formal_default.lm3','d3dea8b83b7e1884e99ac9c660fc305f569eecee920f9c575d88e1ae2cc39f01',R,G+'marks_formal_default.expected',F1,'A','Observed; TwiceArea; main_case','формал под const с умолчанием: twice() = 2','20',
 BASE_OK+' Перевод (форма batch-20: const: int: a 1 в DATA области, run-3128): выход 0, seen 2 = pin ТОЧНО.'),
(G+'marks_many_data.lm3','0e7b94dad65871667d8cccb4b34be8340326fd1c92469959222d2976ba890bbb',R,G+'marks_many_data.expected',F1,'A','Observed; main_case','20 полей под одним const-блоком; сумма читается','20',
 BASE_OK+' '+TR48+' (run-3128): выход 0, seen 210 = pin ТОЧНО.'),
(G+'marks_private_code.lm3','702139f422754766d0993c1df7b46e61cb88847ab5c093fce43cbc760b44ed8e',R,G+'marks_private_code.expected',F1,'A','Observed; main_case','пять форм private на объявлениях кода; чтение в своём объёме','20',
 BASE_OK+' '+TR48+' (run-3128): выход 0, seen 12345678 = pin ТОЧНО.'),
(G+'marks_private_data.lm3','e01628858070114354f3bcec8a50864a8d1e1223572e10c47a8f22d2a2d5ebc5',R,G+'marks_private_data.expected',F1,'A','Observed; main_case','пять форм private на объявлениях данных main','20',
 'БАЗА ЖИВА (run-3130): выход 0. '+TR48+' (run-3131): выход 0, seen 12345678 = pin ТОЧНО.'),
]
count = 0
paths_now = set()
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#') and p[0] != 'path':
        paths_now.add(p[0])
for c in new_cards:
    if c[0] not in paths_now:
        rows.append(chr(9).join(c))
        count += 1
text = NL.join(rows)
if not text.endswith(NL):
    text += NL
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(text)
print('appended', count)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| empty batch:', emptybatch if emptybatch else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
