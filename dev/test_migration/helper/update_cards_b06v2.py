import io
NL = chr(10)
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
upd = {
 'bind_private_formal_explicit.lm3': ('A', '',
  'private: снят с формала (правила 13 и 20, поправка -35); формал int: x стоит первым (правило 3); явный фактический 20. Имя и комментарий приведены к лексической привязке и явному чтению (правило 20). Вызовы: callee 1, f 1; объявление до использования. Повторный RUN (run-316): exit 0, seen 20 = .expected.'),
 'bind_private_inner_shadows.lm3': ('A', '',
  'private: снят с поля Lib (правила 13 и 20, поправка -35); поле int: x 10 + метод read; локальное int: x 3 в read затеняет поле по правилу 29. Имя и комментарий приведены к лексической привязке и явному чтению (правило 20). Обёртка shared снята. Вызовы: read 1, f 1. Повторный RUN (run-316): exit 0, seen 3 = .expected.'),
 'bind_private_receiver.lm3': ('A', '',
  'private: снят с поля Lib (правила 13 и 20, поправка -35); поле int: x 7 читается лексически собственным методом read; x = 11 вызывающего не заменяет. Имя и комментарий приведены к лексической привязке и явному чтению (правило 20). Вызовы: read 1, f 1. Повторный RUN (run-316): exit 0, seen 7 = .expected.'),
 'bind_private_source_explicit.lm3': ('A', '',
  'private: снят (правила 13 и 20, поправка -35); int: x 5 в теле f; значение передано явным фактическим CalleeArea\\callee(x) — передача разрешена (B13). Имя и комментарий приведены к лексической привязке и явному чтению (правило 20). Вызовы: callee 1, f 1. Повторный RUN (run-316): exit 0, seen 5 = .expected.'),
 'bind_private_skip_continue.lm3': ('B', 'правило 20 (назначение теста — сам пропуск защищённого ближнего источника)',
  'private: снят (правила 13 и 20, поправка -35); без обёртки ближний источник x = 2 вызывающего b находится: RUN (run-317) exit 0, seen 2 вместо прежнего 1. Назначение теста — именно пропуск защищённого ближнего источника; по правилу 20 дубль private уходит в историю. Ожидание не подгонялось (указание -35). Вызовы: c 1, b 1, f 1.'),
}
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '06':
        key = p[0].split('/')[-1]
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
c = collections.Counter(r.split(chr(9))[5] for r in out if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '06')
print('tally:', dict(c))
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
