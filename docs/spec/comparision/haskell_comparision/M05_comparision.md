# M05. Void Message procedure without a fabricated reply

## Общий договор

Процедура set сохраняет состояние 1 и не имеет контракта прикладного ответа. Отсутствие результата не должно порождать фиктивный ACK.

**Сопоставимость: аналогия.** lampLoop читает команды без поля для reply и вызывает IO () setter. Nothing завершает внешний тестовый worker. Harness ожидает завершение потока отдельно; эта синхронизация не является ответом на set. Фикстура действительно наблюдает state=1. Отсутствие прикладного reply выражено типом и телом worker; HTTP/Message-доставку LMX и её счётчики этот локальный Haskell-код не исполняет.

## LMX — общая минимальная форма обоих стилей

Единственная операция — void-процедура Message с записью состояния и без выдуманного reply. Обе формы совпадают; возвращаемое значение не добавляется.

```lmx
Lamp:
    int:
        state := 0
        command
    set:
        node\int\state := command
```

[Общий исходник](source/lmx/M05.lm3). Обе формы используют этот текст. 51 непробельных символов; 6 непустых строк. Все объявления и Throws включены.

## Haskell

```haskell
module M05 where

import Control.Concurrent.Chan (Chan, readChan)
import Data.IORef (IORef, writeIORef)

set :: IORef Int -> Int -> IO ()
set = writeIORef

lampLoop :: Chan (Maybe Int) -> IORef Int -> IO ()
lampLoop inbox state = do
  request <- readChan inbox
  case request of
    Just command -> set state command >> lampLoop inbox state
    Nothing -> pure ()
```

[Полный исходник](source/haskell/M05.hs).

## Сравнение

| Аспект | LMX | Haskell |
| --- | --- | --- |
| Представленные формы | Полные процедурная и функциональная записи | Полный самостоятельный модуль; custom helpers указаны явно |
| Договор | Процедура set сохраняет состояние 1 и не имеет контракта прикладного ответа. Отсутствие результата не должно порождать фиктивный ACK. | Наблюдения и пределы соответствия описаны выше |
| Числовой рейтинг | Не применяется к неполной аналогии | Граница аналогии не маскируется совпадением чисел |
| Метрики этой редакции | Полные актуальные исходники | Полный модуль и необходимые собственные зависимости |

Все размеры пересчитаны по актуальным исходникам. Обе LMX-формы включают объявления и полные Throws. Пользовательские Haskell-зависимости учитываются в полной границе один раз; несовпадающие механизмы остаются явно отмеченными аналогиями.

## Ожидаемые результаты

[Контракты и ожидаемые результаты](validation/fixtures.json).

LMX всегда стартует с корня как L3 Thread без DATA и пользовательских аргументов. Именованные операции фикстуры выполняются после старта обычным механизмом вызовов; они не заменяют точку запуска программы.

Источники интерфейсов Haskell: [Haskell 2010 Report: expressions](https://www.haskell.org/onlinereport/haskell2010/haskellch3.html); [base: Data.IORef](https://hackage-content.haskell.org/package/base-4.20.1.0/docs/Data-IORef.html); [base: Control.Concurrent.Chan](https://downloads.haskell.org/ghc/9.6.1/docs/libraries/base-4.18.0.0/Control-Concurrent-Chan.html).

## Размер полного исходника

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 51 | 6 |
| LMX — функциональный | 51 | 6 |
| Haskell | 289 | 11 |
