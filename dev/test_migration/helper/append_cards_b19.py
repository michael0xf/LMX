import io
NL = chr(10)
T = chr(9)
B = chr(92)
F1 = 'fn/sub/collector - helper, ручной перенос'
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
rows = [
(G+'construction_shape_free.lm3','eb5654e6545b26dcb2350f24461bf3fe8a40d73070085a9a3c92975b6d1517ba',R,G+'construction_shape_free.expected',F1,'A','Observed; TakeArea; HolderArea','','19',
 'БАЗА ЖИВА: прежний текст исполняется целиком (выход 0). Перевод (run-2057) --exit 0 PASS: Observed result 7 (умолчание other 2; вызов в if: 0 не выполнялся). Правило 48: одна Observed, релея main нет.'),
(G+'construction_shape_missing.lm3','dc33d8434a73b49caa6bad9af5c6f7a946f936f5c0f520373b6649351619fc8f',R,G+'construction_shape_missing.expected',F1,'A','Observed; TouchArea; TakeArea','','19',
 'БАЗА ЖИВА (выход 0). Перевод (run-2057) --exit 0 PASS: effects 0 — мёртвый вызов в if: 0 не считался. node' + B + 'effects → Observed' + B + 'effects (правило 25).'),
(G+'construction_shape_order.lm3','21b3e6ccc126f060284618fa8503e24b3d4c2ab98b51d2ea7f94822ac5bffed6',R,G+'construction_shape_order.expected',F1,'A','Observed; TouchArea; TakeArea','','19',
 'БАЗА ЖИВА (выход 0). Перевод (run-2057) --exit 0 PASS: effects 0; порядок фактических value := touch(); 2 сохранён (правило 45).'),
(G+'construction_shape_presence.lm3','080ac49bfe7bcb135fc775bd5b43c772fef68834e0eca127cd0e702565245734',R,G+'construction_shape_presence.expected',F1,'A','Observed; ProduceArea; DeferredArea; QualifiedArea; NullRefArea; CharsArea','','19',
 'БАЗА ЖИВА (выход 0). Перевод (run-2057) --exit 0 PASS: effects 0. Умолчание-вызов, const: (правило 46), @: p 0 (правило 48) сохранены; вызовы в if: 0 не выполнялись.'),
(G+'construction_shape_controls.lm2','f62a5d3500840be4ff80ad051d647a2aaa1aeb774ad364ed4616705d01ed6d41',R,G+'construction_shape_controls.expected',F1,'A','Observed; TouchArea; TakeArea; DeferredArea; OpaqueArea','','19',
 'БАЗА ЖИВА (выход 0). Перевод (run-2058) --exit 0 PASS. Позиционный/именованный/whole вызовы сохранены; c.FILE возврата opaque сохранён (правило 33), вызов в if: 0 мёртв; три значения — из корня в Observed (правила 25/48).'),
(G+'construction_shape_zero_word.lm3','6e20b80c382cc401f786e84aa85f12a224ef4e57e074ba492f3c081ff9c15978',R,G+'construction_shape_zero_word.expected',F1,'A','TakeArea','','19',
 'БАЗА ЖИВА (выход 0). Перевод (run-2058) --exit 0 PASS: формал @: p `0` (цитированная голова в позиции типа) сохранён как написано; вызов в if: 0 мёртв.'),
(G+'construction_shape_path_group.lm3','3f125b13852b59cc4b28af3d4ef1ba5737bc77da7af9e2710ce47426366ed029',R,G+'construction_shape_path_group.expected',F1,'B','(пример в drafts/) Observed; Empty; BadArea; Holder','правило 30 (call(Holder)) + целостный фактический','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (исполняется целиком); черновик (run-2058): 5 — расхождение. Причина: call(Holder) — запуск/вызов с данными (правило 30) и whole-фактический с unknown-формалом.'),
(G+'construction_paths_fn_data.lm3','b86ab83f469e8f24f0734429ec369adb0f3516b6a78665e2a00192066237500b',R,G+'construction_paths_fn_data.expected',F1,'B','(пример в drafts/) Observed; FArea; D','ссылки на части fn из внешнего места','19',
 'ПОПЫТКА (две орфографии): FArea' + B + 'f' + B + 'data и прежнее голое f' + B + 'data — обе отвечают 3 против базы 0 (run-2058/2059). Причина: ссылки на data/args/code части fn из внешнего места — маршрут не решён. drafts/. length(D[1]/D[2]) сохранены.'),
(G+'construction_shape_duplicate.lm3','b2f32a6690000e6231af8f4a142880fffd15ca80bb40e1ae078dade3a7182dfd',R,G+'construction_shape_duplicate.expected',F1,'B','(пример в drafts/) Observed; TouchArea; TakeArea','дублированный именованный фактический','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: build 5; черновик (run-2060): 0 — отказ НЕ воспроизведён в форме области (if: 0 + вызов метода). Причина не установлена — наблюдение маршрутов записано.'),
(G+'construction_shape_unknown.lm3','859d7138ac8bdc2d73e49bae7ede5b2be1878e30effda408a1fade7a0c72748c',R,G+'construction_shape_unknown.expected',F1,'B','(пример в drafts/) Observed; TouchArea; TakeArea','неизвестный формал именованного фактического','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: build 5; черновик (run-2060): 0 — отказ не воспроизведён. Наблюдение записано.'),
(G+'construction_shape_nested.lm3','c62fbd9b00e6337f791cbebcad964536d599054062132a030a881ec1e1357ed1',R,G+'construction_shape_nested.expected',F1,'B','(пример в drafts/) MainArea','правило 36 (fn в теле)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: build 5; черновик (run-2060): 0 — отказ не воспроизведён. Наблюдение записано.'),
(G+'construction_shape_for_body.lm3','9745375722041c71357b2ea964a43f8ecb0750116a73bd6cd3462bf137ecefc6',R,G+'construction_shape_for_body.expected',F1,'B','(пример в drafts/) MainArea','правило 36 (fn в теле for)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: build 5; черновик (run-2060): 0 — отказ не воспроизведён. Наблюдение записано.'),
(G+'construction_path_ambiguous.lm3','4734266d12c25457446b6deaa178f061ef0d57d069c2ac4d17085c4a7af23a84',R,G+'construction_path_ambiguous.expected',F1,'A','D; C','','19',
 'Негативный воспроизведён: две пары f в одной S — база 5, черновик (run-2063) 5 = базе (неоднозначность пути S' + B + 'f отказывает одинаково; уточнение правила 29: повтор имён методов в области отказывает, не затеняет — наблюдение). Формы сохранены как написаны.'),
(G+'copy_ambiguous_refused.lm3','a4a9b10881935c723e89256b6a20d7cf3be99f9e85502fd77f87ad815daa5a2b',R,G+'copy_ambiguous_refused.expected',F1,'A','Scope','','19',
 'Негативный воспроизведён: две пары pick в одной Scope — база 3, черновик (run-2061) 3 = базе. Та же природа отказа, что у construction_path_ambiguous. Формы data:/return:/code: внутри fn сохранены как написано.'),
]
with io.open('cards.tsv', 'a', encoding='utf-8', newline='') as f:
    for r in rows:
        f.write(T.join(r) + NL)
print('appended', len(rows))
import collections
rows2 = [r for r in io.open('cards.tsv', encoding='utf-8').read().splitlines() if r and not r.startswith('#')]
n = 0
for r in rows2:
    p = r.split(chr(9))
    if len(p) > 8 and p[8] == '19':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '19')
print('batch 19 rows:', n, 'tally:', dict(c))
# byte guard per -48
b = open('cards.tsv','rb').read()
bad = [byte for byte in set(b) if byte < 32 and byte not in (9, 10, 13)]
print('control bytes:', bad if bad else 'NONE')
import hashlib
print('cards.tsv', hashlib.sha256(b).hexdigest())
