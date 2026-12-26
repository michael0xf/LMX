# Прямой вызов и вызов по пути в ядре 218

Программа компилирует два метода `first` одинаковой подписи в разных
группах. После обмена ячейками графа она вызывает первый метод напрямую
и посылает письмо `post` на тот же путь. Для проверки из корня проекта
укажите инструмент 218 в переменной `TOOL` и компилятор в `CC`.

```sh
p=docs/runtime_server/agent/probes/native
out=$(mktemp -d)
EXTRA_PACKAGES=door MODULES="$p/probe.lm2" PROGRAM="$p/program.lm2" \
  sh docs/com.mtk.map/http/app/check/build.sh "$TOOL" "$out/build" &&
  (cd "$out/build" && ./product/lmx)
grep 'int \(before\|after\) = l_NativeProbe_' "$out/build/product/lmx.c"
```

Ожидается `before=10 direct=10 post=20` и код выхода 0. В сгенерированном
C для `before` и `after` виден вызов одной и той же функции. Письмо
разрешает путь заново. Чтобы уже скомпилированные прямые вызовы менялись
вместе с графом, нужен механизм косвенного вызова в точках вызова
или пересборка вызывающего кода.
