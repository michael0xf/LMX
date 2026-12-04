import io
NL = chr(10)
T = chr(9)
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
D = 'selfbuild/tests/dyn/'
rows = [
(D+'until_outer_local_control.lm2','86a716e67aae6b01634345bfa09ed1ca3b210b200339db11f5b3a5b840244fec','selfbuild/inputs.list (runs, код 7)',D+'until_outer_local_control.expected',F1,'A','PeekArea; ProbeD4cArea','','17',
 'Контроль: t объявлен ДО блока — привязка переживает обороты, n = 1. БАЗА: жива, 7. Перевод (run-1137) --exit 7 PASS (peek из области читает локаль вызывающего — свободное имя на один уровень работает).'),
(D+'until_body_locals.lm2','83474fb4ad16a95d333ffc37252d627185f96b29f1ae0f2dce5de644cbb98ebf','selfbuild/inputs.list (runs, код 7)',D+'until_body_locals.expected',F1,'B','(пример в drafts/) PeekArea; ProbeD4Area','','17',
 'Перевод в drafts/. БАЗА: 83 = черновик 83 (run-1143) — интерпретатор не держит привязку локали блока (peek видит корневую 100, цикл до n=3); перевод не расходится. Норма шапки (n=1) и поведение расходятся — наблюдение; блочные локали ждут решения.'),
(D+'unary_complement.lm2','c03f152a79b75167af481eb33b7157343c8daf2c2dd727f6eff13928eaf336fe','selfbuild/inputs.list (runs, код 7)',D+'unary_complement.expected',F0,'B','(набросок)_areas; Observed','унарные операции/дополнение — очередь base-first','17',
 'Текст не готовился. БАЗА: 3 (интерпретатор не исполняет прежний текст). Унарные операции над значениями (13 форм) — перенос в очереди.'),
(D+'unary_data_selection.lm2','3f6db23468b22af6e0f77e58ae64cb550946e9f27c470155e878603027cf86e5','selfbuild/inputs.list (runs, код 7)',D+'unary_data_selection.expected',F0,'B','(набросок)_areas; Observed','унарный выбор данных — очередь base-first','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'var_ordinary_child.lm2','5da4ed579a39603d3a0c9653b80199c93dbbd169feb0c402ee96713c58e929ca','selfbuild/inputs.list (runs, код 7)',D+'var_ordinary_child.expected',F0,'B','(набросок)_areas; Observed','переменные/потомки — очередь base-first','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'var_own_fields.lm2','a5d27bf11fef791e7e6a23c340e44dbf87a49bd29e3f88f444e55cb72f35081e','selfbuild/inputs.list (runs, код 7)',D+'var_own_fields.expected',F0,'B','(набросок)_areas; Observed','собственные поля переменных (правила 16/18)','17',
 'Текст не готовился. БАЗА: 3. Собственные поля (12 форм) — явные пути, родственник sub_parts. Текст в очереди.'),
(D+'var_own_nested.lm2','d0eba597b50451b0efbbc2f0bf5deec9469360004917c7d2b7d3bb21cd230883','selfbuild/inputs.list (runs, код 7)',D+'var_own_nested.expected',F0,'B','(набросок)_areas; Observed','вложенные собственные поля','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'var_own_repeat_receive.lm2','f0072518fd5d91f25605c2d13019eb9cd82fcd30e6fe73a10a958833c32eca6c','selfbuild/inputs.list (runs, код 7)',D+'var_own_repeat_receive.expected',F0,'B','(набросок)_areas; Observed','повторный приём собственных полей','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'var_own_repeat_unavailable.lm2','6075b86ac74c865429839a7df927179668a0bd76fc21c03d927aa647f1a7f86c','selfbuild/inputs.list (runs, код 7)',D+'var_own_repeat_unavailable.expected',F0,'B','(набросок)_areas; Observed','недоступный маршрут повторного приёма (срез 297)','17',
 'Текст не готовился. БАЗА: 5. Текст в очереди.'),
(D+'walk_private_header.lm2','69174babf1f6026dae4669548ee5ded521ab578bad43e3dbbce03f5f9229da75','selfbuild/inputs.list (runs, код 7)',D+'walk_private_header.expected',F0,'B','(набросок)_areas; Observed','заголовок walk-маршрута (private)','17',
 'Текст не готовился. БАЗА: 3. walk-маршрут/заголовки — маршрут ходока. Текст в очереди.'),
(D+'walk_public_header_control.lm2','20c344ce140673510e866e9c9f77488edceae83720472fbdf80d7d9e16e2d9be','selfbuild/inputs.list (runs, код 7)',D+'walk_public_header_control.expected',F0,'B','(набросок)_areas; Observed','заголовок walk-маршрута (public)','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'whole_arguments.lm2','3dab63af052b1725a79e0463df531b79b94aa54cda40e01a67aa977fa948c759','selfbuild/inputs.list (runs, код 7)',D+'whole_arguments.expected',F0,'B','(набросок)_areas; Observed','целостные фактические (24 формы) — очередь base-first','17',
 'Текст не готовился. БАЗА: 3. Целостная передача аргументов (24 формы) — большой перенос в очереди.'),
(D+'whole_direct_fields.lm2','776e474a8294782cbad25c09605e3e233051867b33de1eae1f5a2991730d7154','selfbuild/inputs.list (runs, код 7)',D+'whole_direct_fields.expected',F0,'B','(набросок)_areas; Observed','прямые поля целостной передачи','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'whole_field_refused.lm2','825bc6d7dabcbf2e5a7c1ab4b2aea9cad1ae69c4a8033e7af454c7d99690a97e','selfbuild/inputs.list (runs, код 7)',D+'whole_field_refused.expected',F0,'B','(набросок)_areas; Observed','отказ поля целостной передачи','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'whole_unsupplied_formal.lm2','ad3e08ea46e02e6ca1e773fdc0612190af9fea0c00c41b211b8bc80ddf186ecd','selfbuild/inputs.list (runs, код 7)',D+'whole_unsupplied_formal.expected',F0,'B','(набросок)_areas; Observed','непоставленный формал целостной передачи','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
(D+'write_through_address.lm2','e6119e8549fda256d2fd7096dfe4a356dfc674be6e6c7e7bf542a2c741c385b2','selfbuild/inputs.list (runs, код 7)',D+'write_through_address.expected',F0,'B','(набросок)_areas; Observed','запись по адресу','17',
 'Текст не готовился. БАЗА: 3. Запись сквозь адрес — маршрут адресации. Текст в очереди.'),
(D+'written_form.lm2','6741239bf0778c21af44e84dd2527b3cf61378c307d46dc2f81fb27bf45b4e99','selfbuild/inputs.list (runs, код 7)',D+'written_form.expected',F0,'B','(набросок)_areas; Observed','написанная форма (33 формы) — очередь base-first','17',
 'Текст не готовился. БАЗА: 3. Большой перенос в очереди.'),
(D+'written_path_form.lm2','8e66d1ef1b8055b0839d370a6a7b9642ac6bfb91cf8c5aaff3d02501f6beaee1','selfbuild/inputs.list (runs, код 7)',D+'written_path_form.expected',F0,'B','(набросок)_areas; Observed','написанная форма пути','17',
 'Текст не готовился. БАЗА: 3. Текст в очереди.'),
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
    if len(p) > 8 and p[8] == '17':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '17')
print('batch 17 rows:', n, 'tally:', dict(c))
