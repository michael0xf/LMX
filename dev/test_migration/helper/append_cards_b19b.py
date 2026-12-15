import io
NL = chr(10)
T = chr(9)
B = chr(92)
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
rows = [
(G+'construction_paths.lm3','a1be70b682f3bee9aa5ddee3e780d59c843532ce6998efcb215b5636ecdca8bb',R,G+'construction_paths.expected',F1,'B','(файл уже в @:-форме; кейсы path/occurrence/mutable/atoms/index/frames/f_parts/atom_formal)','изоляция отказавшего кейса','19',
 'ПОПЫТКА: файл уже в области-форме с префиксами cp_*; БАЗА: 3 (интерпретатор отказывает один из кейсов). Изоляция отказавшего кейса — следующая очередь; класс после изоляции.'),
(G+'construction_shape_runtime_guard.lm2','3a4ec3723c955ce7eba201f0decccd7201bac17e118abcb8fa5fe55747329195',R,G+'construction_shape_runtime_guard.expected',F1,'B','(пример в drafts/) Observed; TouchArea; OpaqueArea; held','правило 30 (вызов через held) + правило 33 (c.FILE)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 5; черновик (run-2110): 3 — расхождение. Причина: вызов held(touch()) через удержанную ссылку на opaque с c.FILE (правила 30/33).'),
(G+'control_missing.lm3','5fce9915c7f852d9643d9ff7f626c59b2f22412937b594f410aa3760d5f5e28a',R,'(файла .expected нет)',F0,'B','(набросок) TickArea; MainArea; Observed','правило 30 (call: Empty Code)','19',
 'Текст не готовился. БАЗА: 5. call: Empty Code — двухоперандный call (правило 30, B-список); родич code_data_missing. Файла .expected нет.'),
(G+'copy_binding_walk.lm3','abe5fa6c487b9d1d9487057840d8dc429bd6383a3d01f5113731e1b0315e9f94',R,G+'copy_binding_walk.expected',F1,'B','(пример в drafts/) Observed; LeafArea; held','ссылки на части fn (leaf\\data)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая); черновик (run-2106): 3 — расхождение. Причина: ссылки leaf\\data и held\\data из внешнего места (та же стена, что paths_fn_data).'),
(G+'copy_callable_current.lm3','83ad2909eee60496318c405507751cb9200dcb5df3f1feeabb60e2a4d03ab0b8',R,G+'copy_callable_current.expected',F1,'B','(пример в drafts/) Observed; LeafArea; descriptor','правило 32/35 (merge(leaf), descriptor\\data, clone)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая); черновик (run-2106): 3 — расхождение. Причина: merge(leaf), descriptor\\data\\count, clone descriptor — маршруты правил 32/35.'),
(G+'copy_held_state.lm3','31fb33b8e72e70d81dbd7bb466fe954da702fad5629f7d776d2726ad84896e88',R,G+'copy_held_state.expected',F1,'B','(пример в drafts/) LeafArea; HoldArea; copied','ссылки на части fn + merge(hold\\data)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая); черновик (run-2111): 3 — расхождение. Причина: удержанные ссылки на части fn и merge(hold\\data) с записями сквозь них.'),
(G+'copy_named_parts.lm3','7e2c828b747cce17dca6073470a3ee47aa10bcb482b9261064f83752314cebee',R,G+'copy_named_parts.expected',F1,'B','(пример в drafts/) Observed; Scope; duplicate','правило 32/35 (анонимная пара с name:, merge(Scope))','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая); черновик (run-2107): 3 — расхождение. Причина: анонимная пара (name: name; args…; code…) и merge(Scope) — маршруты правил 32/35.'),
(G+'construction_paths_owned_data.lm3','84111862ba8f44cf071fd30c50f30afd637592770bd8eb0b007a728881a17865',R,G+'construction_paths_owned_data.expected',F1,'B','(пример в drafts/) Observed; AArea; OuterArea; descriptor; Hold','ссылки на части fn + length(code[0])','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая); черновик (run-2107): 3 — расхождение. Причина: пути Hold\\held\\data\\inner\\code[0] и (A)\\A — части fn из внешнего места.'),
(G+'copy_declaration_refused.lm3','4642bbbe02e65a99aedd037ef64ca03551b1473ef7f367e4f71dfb08524a6b41',R,G+'copy_declaration_refused.expected',F1,'B','(пример в drafts/) Scope','лишняя часть extra: () в паре fn','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: build 5; черновик (run-2108): 3 — отказ НЕ воспроизведён (код другой). Наблюдение записано.'),
(G+'copy_descriptor_refused.lm3','69456df3d4f5de873fa5d7dfeab28f3c490b417e2fa3ed3307c7ed3e724235bc',R,G+'copy_descriptor_refused.expected',F1,'B','(пример в drafts/) Observed; LeafArea; descriptor','правило 32/35 (вызов merge-копии)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 5; черновик (run-2108): 3 — отказ не воспроизведён (код другой). Наблюдение записано.'),
(G+'copy_pending_refused.lm3','2e306e6c6e83351d43181a33b2bafa79439038a3ec911722c5344d150cb41ff7',R,G+'copy_pending_refused.expected',F1,'B','(пример в drafts/) Scope','ожидание/неоднозначность вызова Scope\\g()','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-2109): 0 — отказ не воспроизведён. Наблюдение записано.'),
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
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '19')
print('batch 19 rows:', n, 'tally:', dict(c))
b = open('cards.tsv','rb').read()
bad = [byte for byte in set(b) if byte < 32 and byte not in (9, 10, 13)]
print('control bytes:', bad if bad else 'NONE')
import hashlib
print('cards.tsv', hashlib.sha256(b).hexdigest())
