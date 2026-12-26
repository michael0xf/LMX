# Находки

Ядро 222. Обе дороги на Linux: переводчик с TinyCC и бегун. Повтор: `sh ../run/compare.sh`.

## 1. Выход корня: ни одна дорога не следует фразе книги

`html/LMX_semantics.en.md:3641`: «The root's last evaluated expression supplies the file's exit value.»

Метод `F\f()` возвращает 85.

| Программа | Последние строки корня | Переводчик | Интерпретатор |
| --- | --- | ---: | ---: |
| | `F\f()` | 85 | 85 |
| [call_in_if](call_in_if.lm2) | `if: 1` и внутри `F\f()` | 0 | 85 |
| [call_in_while](call_in_while.lm2) | `while:` с `F\f()` и `x += 1` | 0 | 85 |
| [call_then_assign](call_then_assign.lm2) | `F\f()`, затем `x := 3` | 0 | 85 |
| [call_then_printf](call_then_printf.lm2) | `F\f()`, затем `c.printf("a\n")` | 0 | 85 |
| [cond_only](cond_only.lm2) | `if: F\f() = 0`, тело не исполнялось | 0 | 85 |
| [exit_assign](exit_assign.lm2) | `x :int F\f()`, затем `x := 3` | 0 | 85 |
| [exit_inner](exit_inner.lm2) | `c.printf("%d\n" F\f())` | 0 | 85 |
| [sum_of_call](sum_of_call.lm2) | `F\f() + 1` | **0** | отказ словами |
| [exit_sum](exit_sum.lm2) | `x + 1`, где `x` равен 85 | **0** | отказ словами |

- Переводчик берёт выход только у вызова, который сам стоит последней строкой корня. `x + 1` последней строкой он принимает и молча отдаёт 0: это неверный ответ.
- У интерпретатора одно место результата на все вызовы, `state\result`. Туда пишет `return` любого метода, и корень отдаёт последнее, что вернул кто угодно (`kernel/interpreter.lm2`, `entered`, строка `if: frame\rooted = 0`).

Не решено, что считать последним вычисленным выражением: присваивание, условие `if:`, вызов C, результат которого не взят.

## 2. Место корня, изменённое корнем

[root_place](root_place.lm2): `q :int 5`, затем `q := 9`, метод читает `q`. Переводчик печатает 5 и 5, интерпретатор 5 и 9. Верно второе.

## 3. Объявление `Имя :: (…)` в корне

[root_signature](root_signature.lm2) (книга, `s1110`): переводчик исполняет, интерпретатор на строке `SelectSignature :: (…)` говорит «a statement of this form is not interpreted yet». Так стоят 14 программ книги. Объявления корня интерпретатор узнаёт по `Walk\state_holder_name_body_to_int\declares`, а знака `::` это правило не знает; переводчик пропускает его в `walk.lm2` отдельно.
