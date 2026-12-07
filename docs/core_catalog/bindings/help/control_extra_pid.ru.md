# control_extra:pid — справка по методам

Закреплённая версия исходников: `snapshot b871f94ebbeb`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_3b81ddd5a532c191"></a>
## `PIDController_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pid` | `@PIDController` | — |

```c
void PIDController_Init ( PIDController * pid )
```

**Нативный результат:** `void`.

**Форма вызова [`PIDController_Init`](../control.lm2#L35):**

```lm2
control\pid\PIDController_Init(input_pid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [PID.h:36](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_939f3e869425716a"></a>
## `PIDController_Update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pid` | `@PIDController` | — |
| `setpoint` | `float` | — |
| `measurement` | `float` | — |

**Тип результата LMX:** `float`.

```c
float PIDController_Update ( PIDController * pid , float setpoint , float measurement )
```

**Нативный результат:** `float`.

**Форма вызова [`PIDController_Update`](../control.lm2#L26):**

```lm2
control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [PID.h:37](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
