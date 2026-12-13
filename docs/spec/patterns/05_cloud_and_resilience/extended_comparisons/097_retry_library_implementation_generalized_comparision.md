# 097. RetryPost — asynchronous retry implementation: общий договор

Действующие общие определения извлечены из единого ядра. Эта отдельная пара сохраняет свой договор; её размер не подменяет размер клиентского вызова.

## Договор

Сохранить503,503,200 с3 попытками/задержками1,2 и503,200 с2 попытками/без задержки. Дополнительно проверить400, один attempt, отказ predicate, cancel, timeout, late completion и один итог.

Итог после конечного budget; повтор допускает только retryOn. Timeout/cancel завершают policy один раз; поздняя работа может завершиться позже и удерживает необходимые ресурсы.

Полная конечная retry-policy, не весь Polly/backoff: без jitter/Retry-After/circuit breaker/durable log. Типы общие. LMX worker/clock используют существующие Thread launcher и OS delay provider; алгоритм retry выписан. Отказ доставки отличен от application failure. Cancel прекращает планирование; некооперативная работа удерживает Settled.

## LMX

```lmx
FxRetryEmptyFailure:
    []char: name
    return: @
    make:
        @: outcome := (int: ok := 0; @: value := 0; []char: failure := ""; @: payload := 0)
        sys\resize(outcome\failure, length(name))
        outcome\failure := name
        @: emptyPayload := ()
        outcome\@\payload := emptyPayload
        return: outcome

FxRetryPostResult:
    []char: kind := ""
    int: attempts := 0
    @: outcome := 0

FxRetryPostJob:
    @: request := 0
    @: retryOn := 0
    @: delay := 0
    @: complete := 0
    int: limit := 0
    int: pause := 0
    int: maxPause := 0
    int: timeoutMs := 0
    int: attempts := 0
    int: completed := 0
    int: pending := 0
    @: finalResult := 0
    int: notificationUndelivered := 0
    dispatch:
        if: node\int\completed != 0
            return
        node\int\attempts += 1
        node\int\pending += 1
        @: request := node\@\request
        post:
            ask:
                request()
            answer:
                Replies\accept
            timeout:
                ms:
                    int: time := node\int\timeoutMs
            ---
            undelivered:
                Events\undelivered()
            unanswered:
                Events\unanswered()
            catch:
                FxKernelFailure:
                    Events\failed("FxKernelFailure")
                FxTypeToken:
                    Events\failed("FxTypeToken")
    ---
    Events:
        []char: failure
        failed:
            @: job := parent(node)
            job\int\pending -= 1
            job\Completion\finish("requestFailure", FxRetryEmptyFailure\make(failure))
        undelivered:
            @: job := parent(node)
            job\int\pending -= 1
            job\Completion\finish("undelivered" 0)
        unanswered:
            @: job := parent(node)
            job\Completion\finish("timeout" 0)
    ---
    Control:
        cancel:
            @: job := parent(node)
            int: accepted := job\int\completed = 0
            job\Completion\finish("cancelled" 0)
            return: accepted
        return: int
        settled:
            @: job := parent(node)
            return: job\int\pending = 0
    ---
    Result:
        return: @
        read:
            @: job := parent(node)
            return: job\@\finalResult
        undelivered:
            @: job := parent(node)
            job\int\notificationUndelivered := 1
            return: job\@\finalResult
    ---
    Completion:
        []char: kind
        @: outcome
        finish:
            @: job := parent(node)
            if: job\int\completed != 0
                return
            @: result := ([]char: kind := ""; int: attempts := 0; @: outcome := 0)
            sys\resize(result\[]char\kind, length(kind))
            result\[]char\kind := kind
            result\int\attempts := job\int\attempts
            result\@\outcome := outcome
            job\@\finalResult := result
            job\int\completed := 1
            @: complete := job\@\complete
            post:
                ask:
                    complete(result)
                undelivered:
                    Result\undelivered()
    ---
    Replies:
        @: outcome
        accept:
            @: job := parent(node)
            job\int\pending -= 1
            if: job\int\completed != 0
                return
            if: job\int\attempts >= job\int\limit
                job\Completion\finish("completed" outcome)
                return
            @: accepted := FxApply\apply(job\@\retryOn, FxOne\make(FxRecords\reference(outcome)))
            if: FxSeqPredicate\truth(accepted) = 0
                job\Completion\finish("completed" outcome)
                return
            int: duration := job\int\pause
            int: maximum := job\int\maxPause
            if: duration > maximum - duration
                job\int\pause := maximum
            else:
                job\int\pause := duration + duration
            if: duration = 0
                job\dispatch()
                return
            job\int\pending += 1
            @: delay := job\@\delay
            post:
                ask:
                    delay(duration)
                answer:
                    job\DelayReply\elapsed
                timeout:
                    ms:
                        int: time := job\int\timeoutMs
                ---
                unanswered:
                    DelayReply\unanswered()
                undelivered:
                    DelayReply\undelivered()
            ---
            catch:
                @: failure
                FxCallFailure:
                    job\Completion\finish("policyFailure" failure)
                FxKernelFailure:
                    job\Completion\finish("policyFailure", FxRetryEmptyFailure\make("FxKernelFailure"))
                FxTypeToken:
                    job\Completion\finish("policyFailure", FxRetryEmptyFailure\make("FxTypeToken"))
                FxPredicate:
                    job\Completion\finish("policyFailure", FxRetryEmptyFailure\make("FxPredicate"))
                ReceiverIndex:
                    job\Completion\finish("policyFailure", FxRetryEmptyFailure\make("ReceiverIndex"))
                FxRecordArity:
                    job\Completion\finish("policyFailure", FxRetryEmptyFailure\make("FxRecordArity"))
    ---
    DelayReply:
        int: acknowledgement
        unanswered:
            @: job := parent(node)
            job\Completion\finish("delayTimeout" 0)
        undelivered:
            @: job := parent(node)
            job\int\pending -= 1
            job\Completion\finish("delayUndelivered" 0)
        elapsed:
            @: job := parent(node)
            job\int\pending -= 1
            if: job\int\completed != 0
                return
            if: acknowledgement != 1
                job\Completion\finish("delayFailure" 0)
                return
            job\dispatch()

FxRetryPost:
    @: request
    @: retryOn
    int: attempts
    @: delay
    int: firstDelay
    int: maxDelay
    int: timeoutMs
    @: complete
    return: @
    retryPost:
        throws: FxIndex
        if: attempts < 1 || firstDelay < 0 || maxDelay < firstDelay || timeoutMs <= maxDelay
            throw: FxIndex()
        # Deep merge constructs the real job owner before external refs.
        @: job := (merge(@FxRetryPostJob, ()))
        job := parent(@job\dispatch)
        job\@\request := request
        job\@\retryOn := retryOn
        job\int\limit := attempts
        job\@\delay := delay
        job\int\pause := firstDelay
        job\int\maxPause := maxDelay
        job\int\timeoutMs := timeoutMs
        job\@\complete := complete
        job\dispatch()
        return: job

FxRetryOperationMessage:
    @: operation
    @: arguments := ()
    return: @
    run:
        throws: copy(@FxThrows\kernel)
        return: FxTry\attempt(operation arguments)

FxRetryDelayMessage:
    @: wait
    int: duration
    return: int
    elapsed:
        wait(duration)
        return: 1
```

[Исходник](source/lmx/097_retry_library_implementation_generalized.lm3)

Точные общие определения FxRetryEmptyFailure, FxRetryPostResult, FxRetryPostJob, FxRetryPost, FxRetryOperationMessage, FxRetryDelayMessage из текущего ядра. Общий договор сохраняет явно указанные типы, контекст вызова и отказы.  В каждом из двух мест выбора соседние обработчики объединены в один catch с общим DATA. Поле failure без required читает только FxCallFailure; остальные обработчики допускают его пропуск и не обращаются к нему.

## Go

```go
package retrycomparison

import (
    "context"
    "errors"
    "time"
)

type Outcome[T any] struct { Value T; Err error }
type Result[T any] struct { Kind string; Attempts int; Outcome *Outcome[T] }
type Job[T any] struct {
    Result <-chan Result[T]
    Settled <-chan struct{}
    cancel context.CancelFunc
}
func (j *Job[T]) Cancel() { j.cancel() }

func wait(ctx context.Context, duration time.Duration) error {
    timer := time.NewTimer(duration)
    defer timer.Stop()
    select {
    case <-timer.C: return nil
    case <-ctx.Done(): return ctx.Err()
    }
}

// Result is published once. Settled additionally waits for an outstanding
// operation/delay after cancellation or timeout; cancellation is cooperative.
func Start[T any](parent context.Context,
    operation func(context.Context) (T, error),
    retryOn func(Outcome[T]) (bool, error), attempts int,
    firstDelay, maxDelay, attemptTimeout time.Duration,
    delay func(context.Context, time.Duration) error) (*Job[T], error) {
    if parent == nil || operation == nil || retryOn == nil || attempts < 1 ||
       firstDelay < 0 || maxDelay < firstDelay || attemptTimeout <= maxDelay {
        return nil, errors.New("invalid retry policy")
    }
    if delay == nil { delay = wait }
    ctx, cancel := context.WithCancel(parent)
    results := make(chan Result[T], 1)
    settled := make(chan struct{})
    job := &Job[T]{results, settled, cancel}
    go func() {
        defer close(settled)
        defer cancel()
        publish := func(kind string, n int, outcome *Outcome[T]) {
            results <- Result[T]{kind, n, outcome}
            close(results)
        }
        pause := firstDelay
        for n := 1; n <= attempts; n++ {
            if ctx.Err() != nil { publish("cancelled", n-1, nil); return }
            callCtx, callCancel := context.WithCancel(ctx)
            reply := make(chan Outcome[T], 1)
            go func() { value, err := operation(callCtx); reply <- Outcome[T]{value, err} }()
            timer := time.NewTimer(attemptTimeout)
            var outcome Outcome[T]
            select {
            case outcome = <-reply:
                timer.Stop()
                callCancel()
            case <-ctx.Done():
                timer.Stop()
                callCancel()
                publish("cancelled", n, nil)
                <-reply
                return
            case <-timer.C:
                callCancel()
                publish("timeout", n, nil)
                <-reply
                return
            }
            if n == attempts { publish("completed", n, &outcome); return }
            again, err := retryOn(outcome)
            if err != nil {
                publish("policyFailure", n, &Outcome[T]{Err: err})
                return
            }
            if !again { publish("completed", n, &outcome); return }
            if pause > 0 {
                delayed := make(chan error, 1)
                duration := pause
                go func() { delayed <- delay(ctx, duration) }()
                delayTimer := time.NewTimer(attemptTimeout)
                select {
                case err := <-delayed:
                    delayTimer.Stop()
                    if err != nil {
                        kind := "delayFailure"
                        if ctx.Err() != nil { kind = "cancelled" }
                        publish(kind, n, &Outcome[T]{Err: err})
                        return
                    }
                case <-ctx.Done():
                    delayTimer.Stop()
                    publish("cancelled", n, nil)
                    <-delayed
                    return
                case <-delayTimer.C:
                    cancel()
                    publish("delayTimeout", n, nil)
                    <-delayed
                    return
                }
            }
            if pause > maxDelay-pause { pause = maxDelay } else { pause += pause }
        }
    }()
    return job, nil
}
```

[Исходник](source/go/097_retry_library_implementation_generalized.go)

Самостоятельная generic asynchronous реализация; Result и Settled различаются. Не используется в039/045.

## C#

```csharp
#nullable enable
using System;
using System.Threading;
using System.Threading.Tasks;

public sealed record RetryOutcome<T>(T? Value, Exception? Error);
public sealed record RetryResult<T>(string Kind, int Attempts, RetryOutcome<T>? Outcome);

public sealed class RetryJob<T> {
    readonly CancellationTokenSource cancellation;
    readonly TaskCompletionSource<RetryResult<T>> result = new(TaskCreationOptions.RunContinuationsAsynchronously);
    readonly TaskCompletionSource settled = new(TaskCreationOptions.RunContinuationsAsynchronously);
    public Task<RetryResult<T>> Result => result.Task;
    public Task Settled => settled.Task;
    public void Cancel() => cancellation.Cancel();
    RetryJob(CancellationToken parent) => cancellation = CancellationTokenSource.CreateLinkedTokenSource(parent);

    public static RetryJob<T> Start(Func<CancellationToken,Task<T>> operation,
        Func<RetryOutcome<T>,bool> retryOn, int attempts,
        TimeSpan firstDelay, TimeSpan maxDelay, TimeSpan attemptTimeout,
        CancellationToken cancellation = default,
        Func<TimeSpan,CancellationToken,Task>? delay = null) {
        ArgumentNullException.ThrowIfNull(operation);
        ArgumentNullException.ThrowIfNull(retryOn);
        if (attempts < 1 || firstDelay < TimeSpan.Zero || maxDelay < firstDelay || attemptTimeout <= maxDelay)
            throw new ArgumentOutOfRangeException(nameof(attempts));
        var job = new RetryJob<T>(cancellation);
        _ = job.Run(operation, retryOn, attempts, firstDelay, maxDelay, attemptTimeout, delay ?? Task.Delay);
        return job;
    }

    async Task Run(Func<CancellationToken,Task<T>> operation, Func<RetryOutcome<T>,bool> retryOn,
        int attempts, TimeSpan pause, TimeSpan maxDelay, TimeSpan timeout,
        Func<TimeSpan,CancellationToken,Task> delay) {
        var token = cancellation.Token;
        Task? pending = null;
        int completedAttempts = 0;
        try {
            for (int n = 1; n <= attempts; n++) {
                token.ThrowIfCancellationRequested();
                completedAttempts = n;
                RetryOutcome<T> outcome;
                using var attempt = CancellationTokenSource.CreateLinkedTokenSource(token);
                using var alarmCancellation = new CancellationTokenSource();
                try {
                    Task<T> call = operation(attempt.Token);
                    pending = call;
                    Task alarm = Task.Delay(timeout, alarmCancellation.Token);
                    Task cancelled = Task.Delay(Timeout.InfiniteTimeSpan, token);
                    Task winner = await Task.WhenAny(call, alarm, cancelled).ConfigureAwait(false);
                    alarmCancellation.Cancel();
                    if (winner != call) {
                        attempt.Cancel();
                        result.TrySetResult(new(winner == alarm ? "timeout" : "cancelled", n, null));
                        return;
                    }
                    outcome = new(await call.ConfigureAwait(false), null);
                    attempt.Cancel();
                } catch (OperationCanceledException) when (token.IsCancellationRequested) { throw; }
                  catch (Exception error) { outcome = new(default, error); }
                pending = null;
                if (n == attempts || !retryOn(outcome)) {
                    result.TrySetResult(new("completed", n, outcome));
                    return;
                }
                if (pause > TimeSpan.Zero) {
                    pending = delay(pause, token);
                    try { await pending.WaitAsync(timeout,token).ConfigureAwait(false); }
                    catch (TimeoutException) when (!pending.IsCompleted) {
                        result.TrySetResult(new("delayTimeout",n,null));
                        cancellation.Cancel();
                        return;
                    }
                    catch (OperationCanceledException) when (token.IsCancellationRequested) { throw; }
                    catch (Exception error) {
                        result.TrySetResult(new("delayFailure",n,new(default,error)));
                        return;
                    }
                    pending = null;
                }
                pause = pause.Ticks > maxDelay.Ticks-pause.Ticks ? maxDelay : TimeSpan.FromTicks(pause.Ticks+pause.Ticks);
            }
        } catch (OperationCanceledException) when (token.IsCancellationRequested) {
            result.TrySetResult(new("cancelled", completedAttempts, null));
        } catch (Exception error) {
            result.TrySetResult(new("policyFailure", completedAttempts, new(default, error)));
        } finally {
            // Observe an outstanding late result/fault before advertising Settled.
            if (pending is not null) { try { await pending.ConfigureAwait(false); } catch { } }
            cancellation.Cancel();
            settled.TrySetResult();
        }
    }
}
```

[Исходник](source/csharp/097_retry_library_implementation_generalized.cs)

Самостоятельный generic RetryJob<T> с Task, отменой, timeout и наблюдением поздней ошибки перед Settled. Не подключается039/045.

## Измерение отдельной реализации

| Язык | Непробельные символы |
| --- | ---: |
| LMX | 3963 |
| Go | 2456 |
| C# | 3462 |

Полный текст каждого листинга включает все объявления, заголовки Throws, аргументы и ссылки; исключений из подсчёта нет.

[Основная пара](../097_retry_library_implementation_comparision.md). [Единые формы](../../UNIFIED_OPERATIONS.md).

Результаты языкового выполнения изменённых исходников не заявлены.
