# Проверка вызовов C из адаптеров LMX

[Проверка](check.py) читает [адаптеры](../../../docs/core_catalog/bindings/typed/) и
[таблицу типов](../../../docs/core_catalog/types/type_table.lmx). Для функции с
фиксированными параметрами GCC сверяет тип указателя на функцию с заголовком C.
Для libcurl компилируется вызов с конкретной константой параметра. Так проверяется,
например, что для кода ответа передан адрес `long`.

Из корня проекта выполните

```sh
python3 -B tests/doc_examples/typed/check.py
```

В этот запуск входят [поиск корней](test_roots.c) и [чтение идентификатора сеанса TLS](test_session_id.c).
Для [проверки передачи локального файла](test_curl.c) с установленной libcurl добавьте
`--local-curl`. Для проверки семи функций LDAP нужны заголовки OpenLDAP и настроенные
APR и APR-util. Если их ещё нет, подготовьте их в отдельном каталоге и укажите его в
`--apr-config`.

```sh
vendor="$PWD/third_party/lmx_c99_compact/vendor"
config="$(mktemp -d)"
mkdir "$config/apr" "$config/apr-util"
(cd "$config/apr" && "$vendor/apr/configure")
(cd "$config/apr-util" && "$vendor/apr-util/configure" --with-apr="$config/apr" --with-ldap)
python3 -B tests/doc_examples/typed/check.py --apr-config "$config" --local-curl
```
