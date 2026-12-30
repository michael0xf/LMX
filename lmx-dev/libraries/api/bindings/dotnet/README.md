# LMX Embedded для C#, Visual Basic и PowerShell

Проект `Lmx/Lmx.csproj` собирает одну библиотеку `Lmx.Managed.dll` для всех трёх языков. Подключите проект через `ProjectReference` или загрузите DLL через `Add-Type`. До первого обращения задайте `LMX_LIBRARY` как абсолютный путь к нативной библиотеке Embedded для вашего процесса.

~~~csharp
using Lmx;

using var ctx = new Context();
using var doc = ctx.Read("count: 0\n");
using (var old = doc.Get("count"))
    doc.PutLong("count", old.AsLong() + 1);
Console.WriteLine(doc.Dumps());
~~~

Контекст сохраняет состояние актора между сообщениями. `MessageText` принимает документ LMX, копирует ответ в строку и освобождает временные значения. Для доступа к полям ответа используйте `using var reply = ctx.Message(request)`. Все результаты типа `Context.Value`, включая найденные поля, принадлежат вызывающему коду. Освобождайте их через `using` или `Dispose()`. Закрытие контекста освобождает оставшиеся значения. В PowerShell используйте `try/finally`, как в [Example.ps1](Example.ps1).

После изменения документа получите нужные поля заново. Прежнее поле может вернуть `LmxException` с кодом `Status.Stale`. Вызовы одного контекста выполняются по очереди. `View()` возвращает копию байтов. Для пропуска аргумента в `Operate` используйте `null`, для значения LMX null вызовите `ctx.Create(Kind.Null)`. `Context.LoaderCheck` и `Context.LoaderApply` возвращают код загрузчика. В PowerShell при явной передаче пустого указателя в параметр типа string используйте `[System.Management.Automation.Language.NullString]::Value`.

## Запуск из этой директории

Нужны .NET SDK 8 и для сценария PowerShell 7.4 или новее. Примеры проверяют чтение, изменение, запись и ответ на `tools/list`.

~~~sh
export LMX_LIBRARY="$HOME/LMX-Embedded/liblmx.so"
dotnet run --project CSharp -- 7200000
dotnet run --project VisualBasic -- 7200000
dotnet build Lmx
pwsh -NoProfile -File ./Example.ps1 7200000
~~~

Первый аргумент добавляет `limit: 7200000` в миллисекундах рядом с `id` внутри `message`. Ядро применяет только увеличение лимита актора. Без аргумента поле пропускается.

Для общей проверки на Linux выполните `sh check.sh "$HOME/LMX-Embedded"`. Вторым аргументом можно передать абсолютный путь к тестовому модулю, собранному из `tests/module.c` проекта API. Пример на C# подключит этот модуль и проверит вызов `test.answer` и выгрузку.
