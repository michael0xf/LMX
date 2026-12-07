# control_extra:pid — справка по методам

Закреплённая версия исходников: `snapshot b871f94ebbeb`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_3b81ddd5a532c191"></a>
## `PIDController_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pid` | `PIDController *` | Параметр исходного C-объявления. |

```c
void PIDController_Init ( PIDController * pid )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
control\pid\PIDController_Init(pid := input_pid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [PID.h:36](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_939f3e869425716a"></a>
## `PIDController_Update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pid` | `PIDController *` | Параметр исходного C-объявления. |
| `setpoint` | `float` | Параметр исходного C-объявления. |
| `measurement` | `float` | Параметр исходного C-объявления. |

```c
float PIDController_Update ( PIDController * pid , float setpoint , float measurement )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
control\pid\PIDController_Update(pid := input_pid; setpoint := input_setpoint; measurement := input_measurement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [PID.h:37](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
