import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk per -48
rows = b.decode('utf-8').split(NL)
B = chr(92)
new_cards = []
def card(path, sha, exp, cls, areas, q, batch, note):
    new_cards.append((path, sha, 'selfbuild/inputs.list + graph-full', exp, 'fn/sub/collector - helper, ручной перенос', cls, areas, q, note))
G = 'selfbuild/tests/graph/'
card(G+'declaration_site_missing.lm3','hash1',G+'declaration_site_missing.expected','B','(пример в drafts/) Observed; Args; D; SideArea; MainArea','правило 30 (call(args := Args; code := D' + B + 'Code) — именованный запуск)','19',
 'ПОПЫТКА (структура правила 48): перевод в drafts/. БАЗА: 3; черновик (run-2124): 5 — расхождение. Причина: именованный запуск с данными (правило 30) + требование приёмки (правило 45).')
card(G+'declaration_site_overlap.lm3','hash2',G+'declaration_site_overlap.expected','A','Observed; DeclarationArea; BareArea','','19',
 'БАЗА: 3; черновик (run-2132) 3 = базе — отказ двойного входа (формал + int: x 100) воспроизведён; Observed 0 = состояние отказа (сравнение по всем записям, -50). bare-часть (x := 2) в той же программе.')
card(G+'declaration_site_reference.lm3','hash3',G+'declaration_site_reference.expected','A','Observed; A; B; DeclarationArea; BareArea','','19',
 'БАЗА: 3; черновик (run-2132) 3 = базе — отказ воспроизведён (формы @: p int и @: p int @(A' + B + 'x) сохранены; правило 48). Observed 0 = состояние отказа.')
card(G+'declaration_site_wrong_type.lm3','hash4',G+'declaration_site_wrong_type.expected','B','(пример в drafts/) WrongArea','форма x(int: y 1) в обёртке данных','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-2132): 8 — расхождение (colon-форма вместо прежнего отказа 3). Причина: форма в обёртке данных — маршрут не решён.')
card(G+'declare_place_body.lm3','hash5',G+'declare_place_body.expected','A','Observed; GArea','','19',
 'Негативный воспроизведён: БАЗА 8 = черновик 8 (run-2130) — colon-форма n: a + 1 на известном месте отказывает при достижении; calls 1 (оператор до неё выполнен) — значения по всем записям (-50). Правило 48: одна Observed.')
card(G+'declare_place_call.lm3','hash6',G+'declare_place_call.expected','A','Observed; FArea','','19',
 'Негативный воспроизведён: БАЗА 8 = черновик 8 (run-2133) — i: f() отказывает до вычисления хвоста; calls 0 (f не вызван). Правило 48.')
card(G+'declared_model_interface.lm3','hash7',G+'declared_model_interface.expected','A','Observed; TouchArea; box (FactModel; FactValue; held)','','19',
 'БАЗА ЖИВА (выход 0). Перевод (run-2131) --exit 0 PASS: effects 0 — интерфейс проверен без запуска Model/default. Формы FactModel/FactValue/@: held сохранены. Правила 25/48.')
card(G+'declarg_a01_literal_matched.lm3','90c8f1dd6574f4fed553104f7da1e6d69695891d2b4b4a6e825be6e7e69e4502',G+'declarg_a01_literal_matched.expected','A','Observed; GArea','','19',
 'Негативный воспроизведён: БАЗА 4 = черновик 4 (run-2153) — объявление-фактический на совпавшей позиции отказывает (Р158); seen 0. Золотой соблюдён.')
card(G+'declarg_a03_absent_name_alone.lm3','5eb8af61ea4261aa0560f2df44b91c0a6e973f7b162f1643471d9613f0f62160',G+'declarg_a03_absent_name_alone.expected','A','Observed; HArea','','19',
 'БАЗА: 0 (интерпретатор не исполняет прежний текст). Перевод (run-2157) --exit 6 PASS: seen 6, calls 0 = .expected ТОЧНО (золотой достигнут переводом; форма на позиции 0, y по умолчанию). Формал @: it сохранён (правило 48).')
card(G+'declarg_a03c_absent_computed_alone.lm3','a573fc62390baa857a8c914208569e7f34f52ba292e405850a68cb5323c0a01e',G+'declarg_a03c_absent_computed_alone.expected','A','Observed; ProducerArea; Any; HArea','','19',
 'БАЗА: 0. Перевод (run-2157) --exit 6 PASS: seen 6, calls 0 = .expected (инициализатор не запущен). Правило 48.')
card(G+'declarg_a02_a04_unread.lm3','hash8',G+'declarg_a02_a04_unread.expected','A','Observed; ProducerArea; HArea','','19',
 'Негативный воспроизведён: БАЗА 4 = черновик 4 (run-2180) — producer не запущен, seen 0, calls 0 = .expected. Правило 48.')
card(G+'declarg_a06_named_on_own_position.lm3','hash9',G+'declarg_a06_named_on_own_position.expected','A','Observed; HArea','','19',
 'Негативный воспроизведён: БАЗА 4 = черновик 4 (run-2180) — форма на своей позиции отказывает (Р158), seen 0 = .expected.')
card(G+'declarg_a03_absent_name_then_positional.lm3','hash10',G+'declarg_a03_absent_name_then_positional.expected','A','Observed; HArea','','19',
 'БАЗА: 0 (не исполняется). Перевод (run-2178) --exit 0 PASS: seen 4, calls 0 = .expected ТОЧНО (форма позиция 0, следующий безымянный — позиция 1).')
card(G+'declarg_a03c_absent_computed_untyped.lm3','hash11',G+'declarg_a03c_absent_computed_untyped.expected','A','Observed; ProducerArea; HArea','','19',
 'БАЗА: 0. Перевод (run-2178) --exit 0 PASS: seen 6, calls 0 = .expected (нетипизированный формал @: it).')
card(G+'declarg_a03c_absent_computed_then_positional.lm3','hash12',G+'declarg_a03c_absent_computed_then_positional.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск объявления-аргумента в расширенных формах','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая, golden seen 4); черновик (run-2178): 4, seen 0 — расхождение: допуск отказывает в расширенной форме (форма + позиционный). Наблюдение записано.')
card(G+'declarg_a03c_then_named_own_position.lm3','hash13',G+'declarg_a03c_then_named_own_position.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск объявления-аргумента (y := 4)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 4); черновик (run-2178): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_a03m_absent_literal_alone.lm3','hash14',G+'declarg_a03m_absent_literal_alone.expected','B','(пример в drafts/) Observed; HArea','допуск объявления-аргумента (@: it Any)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 6); черновик (run-2178): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_a03m_absent_literal_then_positional.lm3','hash15',G+'declarg_a03m_absent_literal_then_positional.expected','B','(пример в drafts/) Observed; HArea','допуск объявления-аргумента','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 4); черновик (run-2178): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_a03n_literal_and_computed_forms_same_kind.lm3','hash16',G+'declarg_a03n_literal_and_computed_forms_same_kind.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск объявления-аргумента (length(it))','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 2, seen2 2); черновик (run-2178): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_a03r_reference_declaration_absent_name.lm3','hash17',G+'declarg_a03r_reference_declaration_absent_name.expected','B','(пример в drafts/) Observed; Any; Pair; HArea','допуск @: item Pair','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 6); черновик (run-2178): 2 — расхождение. drafts/.')
card(G+'declarg_a05_outer_named_inner_name.lm3','hash18',G+'declarg_a05_outer_named_inner_name.expected','A','Observed; HArea','','19',
 'БАЗА: 0 (не исполняется). Перевод (run-2178) --exit 0 PASS: seen 4, calls 0 = .expected (адресат it, внутреннее имя внутри формы).')
card(G+'declarg_a05c_outer_named_computed.lm3','hash19',G+'declarg_a05c_outer_named_computed.expected','B','(пример в drafts/) Observed; ProducerArea; HArea','допуск объявления-аргумента (outer-named computed)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 4); черновик (run-2178): 4, seen 0 — расхождение. drafts/.')
card(G+'declarg_a05m_outer_named_literal.lm3','hash20',G+'declarg_a05m_outer_named_literal.expected','B','(пример в drafts/) Observed; HArea','допуск объявления-аргумента (outer-named literal)','19',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (golden seen 4); черновик (run-2178): 4, seen 0 — расхождение. drafts/.')
count = 0
paths_now = set()
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#'):
        paths_now.add(p[0])
for c in new_cards:
    if c[0] not in paths_now:
        rows.append(chr(9).join(c))
        count += 1
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(rows))
print('appended', count)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
import collections
c2 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '19')
print('batch 19:', dict(c2))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
