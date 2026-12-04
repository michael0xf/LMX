import io
NL = chr(10)
B = chr(92)
upd = {
 ('11','data_field_top_and_nested_control.lm2'): ('A', '',
  'Перенос по -40 (число строки — ожидаемый код, не вход): TopAndNestedArea (поле int: k 5 из обёртки данных — правило 3), ProbeD3cArea. RUN (run-440) --exit 7 PASS (12 = 5+5+2).'),
 ('11','declaration_site.lm2'): ('A', '',
  'Перенос по -40: парный файл declaration_site_part.lm2 включён в один текст (FirstArea + PartLastArea, одинаковые локали p в разных областях). RUN (run-450) --exit 7 PASS (5 и 2).'),
 ('11','declaration_site_part.lm2'): ('A', '',
  'Содержимое части вошло в текст declaration_site.lm2 (PartLastArea); отдельный текст не нужен — парная часть объединена (перенос по -40). RUN — в составе declaration_site (run-450, --exit 7 PASS).'),
 ('11','common_numeric_array.lm2'): ('B', '',
  'Перенос по -40 (drafts/common_numeric_array.lm2.dyn-refusal). RUN (run-440): answered 3 — транспорт Array (запись по индексу сквозь @: формал) отказывает в графовом маршруте; прежний код 7 недостижим. Наблюдение записано; Array/INDEX-уровень ждёт решения.'),
 ('11','comma_boundary.lm2'): ('B', '',
  'Перенос по -40 (drafts/). RUN (run-471): answered 5 — ссылочный уровень @@:/deref/индексы указателей на корне отказывает; прежний код 7 недостижим. Наблюдение записано.'),
 ('11','composed_declares_structure.lm2'): ('B', 'правило 36 (Structure в теле метода)',
  'Причина «машинный вход 7» снята поправкой -40 (число строки — ожидаемый код). Реальная причина: составное объявление box: int: time В ТЕЛЕ метода — объявление Structure в CODE невозможно (правило 36), наблюдение box' + B + 'time недостижимо; корневая часть (holder/timeout/Outer) переводится записями @:, но текст частичный — ждёт решения о телах.'),
}
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9:
        key = (p[8], p[0].split('/')[-1])
        if key in upd:
            cls, q, note = upd[key]
            p[5] = cls
            p[7] = q
            p[9] = note
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
import collections, hashlib
for b in ('10','11'):
    c = collections.Counter(r.split(chr(9))[5] for r in out if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == b)
    print('batch', b, dict(c))
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
