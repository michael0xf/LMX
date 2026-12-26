#!/bin/sh
# mkstub.sh : the wrappers of cases/stub/ and cases/stub.tsv, from the table below: one walked program, one call. A stub `S:` holds
# the method names the program reaches through its pointers; the inputs of the call are its pointer and value fields, by name.
# Only the interpreter road of these counts: the translator already refused these programs in the walk.
set -u
HERE=$(cd "$(dirname "$0")/.." && pwd); cd "$HERE" || exit 2
mkdir -p cases/stub
printf '# case\twrapper\tfiles (from docs/spec): walked programs called for real through stubs; only the interpreter road counts\n' > cases/stub.tsv
n=
while IFS="|" read -r id file methods setup call throws; do
    case $id in ''|'#'*) continue ;; esac
    {
        if [ -n "$methods" ]; then
            printf 'S:\n    return: int\n'
            for m in $methods; do printf '    %s:\n        return: 0\n' "$m"; done
        fi
        printf 'ZProbe:\n    return: int\n    run:\n'
        [ -z "$setup" ] || printf '%s\n' "$setup" | tr ';' '\n' | sed 's/^ */        /'
        printf '%s\n' "$call" | tr ';' '\n' | sed 's/^ */        /'
        printf '        return: 0\n'
        if [ -n "$throws" ]; then
            printf '        catch:\n            carried :@\n'
            for t in $throws; do printf '            %s:\n                return: 100\n' "$t"; done
        fi
    } > cases/stub/$id.lm2
    printf '%s\tcases/stub/%s.lm2\t%s\n' "$id" "$id" "$file" >> cases/stub.tsv
done <<'TABLE'
03-017|patterns/03_domain_and_persistence/examples/lmx/017_unit_of_work.lm3|set entries atomic upsert clear||Work\flush(dirty := @S, db := @S)
03-018|patterns/03_domain_and_persistence/examples/lmx/018_data_mapper.lm3|read write||got :@ Mapper\load(rowStore := @S, id := 7)
03-019|patterns/03_domain_and_persistence/examples/lmx/019_active_record.lm3|upsert||Account\save(db := @S)
03-020|patterns/03_domain_and_persistence/examples/lmx/020_table_data_gateway.lm3|scalar execute||got :int Accounts\balance(db := @S, id := 7)
03-021|patterns/03_domain_and_persistence/examples/lmx/021_row_data_gateway.lm3|execute||got :int Row\update(db := @S)
03-022|patterns/03_domain_and_persistence/examples/lmx/022_dao.lm3|scalar||got :int Service\read(dao := @DbDao, id := 7)
03-025|patterns/03_domain_and_persistence/examples/lmx/025_transaction_script.lm3|readLocked write atomic||Transfer\execute(db := @S, fromId := 1, toId := 2, amount := 30)|Funds
03-027|patterns/03_domain_and_persistence/examples/lmx/027_service_layer.lm3|atomic load debit save||Checkout\execute(db := @S, repository := @S, accountId := 7, amount := 30)
03-028|patterns/03_domain_and_persistence/examples/lmx/028_identity_map.lm3|has set get load||got :@ Session\get(cache := @S, load := @S, id := 7)
03-029|patterns/03_domain_and_persistence/examples/lmx/029_lazy_load.lm3|load||got :int Holder\get(load := @(S\load))
03-030|patterns/03_domain_and_persistence/examples/lmx/030_query_object.lm3|query||got :@ RangeQuery\execute(db := @S, minimum := 100, maximum := 200)|Range
03-033|patterns/03_domain_and_persistence/examples/lmx/033_optimistic_offline_lock.lm3|compareAndSet||Save\execute(db := @S, id := 7, version := 4, cents := 120)|Conflict
03-034|patterns/03_domain_and_persistence/examples/lmx/034_pessimistic_offline_lock.lm3|reserve writeWithLease release||got :int Edit\acquire(locks := @S, db := @S, id := 7, session := 1, token := 1, cents := 5)
04-011|patterns/04_events_and_consistency/examples/lmx/011_cqrs.lm3|publish||WriteMessage\add(transport := @S, amount := 5)|Amount
04-012|patterns/04_events_and_consistency/examples/lmx/012_event_sourcing.lm3|read append||got :int EventMessage\balance(store := @S, expected := 0, delta := 1)
04-041|patterns/04_events_and_consistency/examples/lmx/041_saga.lm3|publish||SagaMessage\handle(transport := @S, kind := 0, ok := 1)
04-048|patterns/04_events_and_consistency/examples/lmx/048_transactional_outbox.lm3|updateAccount insertOutbox atomic pending publish markSent||OutboxMessage\execute(db := @S, accountId := 7, cents := 5, eventId := 1)
04-051|patterns/04_events_and_consistency/examples/lmx/051_sharding.lm3|get|targets :[]@ [@S @S]|got :@ RouterMessage\get(targets := targets, transport := @S, id := 3)|Shard
04-055|patterns/04_events_and_consistency/examples/lmx/055_leader_election.lm3|acquire writeIfCurrent release||got :int CandidateMessage\attempt(coordinator := @S, resource := @S, id := 7)
04-057|patterns/04_events_and_consistency/examples/lmx/057_claim_check.lm3|put publish get consume|payload :[]char "abc"|SenderMessage\send(blobs := @S, transport := @S, payload := payload)
04-086|patterns/04_events_and_consistency/examples/lmx/086_idempotent_consumer_inbox.lm3|tryInsert addBalance atomic ack||InboxMessage\receiveEvent(db := @S, broker := @S, subscriber := 1, eventId := 2, delta := 3)
05-042|patterns/05_cloud_and_resilience/examples/lmx/042_api_gateway.lm3|post||got :int GatewayMessage\dispatch(http := @S, route := 1)
05-044|patterns/05_cloud_and_resilience/examples/lmx/044_sidecar.lm3|append write||AppMessage\run(sidecar := @S, record := 1)
05-049|patterns/05_cloud_and_resilience/examples/lmx/049_cache_aside.lm3|read write||got :int CacheMessage\get(store := @S, value := 1)
05-053|patterns/05_cloud_and_resilience/examples/lmx/053_queue_based_load_leveling.lm3|push size pop process||BufferMessage\accept(queue := @S, process := @S, job := 1)
05-054|patterns/05_cloud_and_resilience/examples/lmx/054_competing_consumers.lm3|size pop process received take||got :int JobQueueMessage\take(queue := @S)
05-087|patterns/05_cloud_and_resilience/examples/lmx/087_backpressure.lm3|accept||got :int ProducerMessage\grant(consumer := @S, value := 1);got2 :int ProducerMessage\offer(consumer := @S, value := 1)
02-009|patterns/02_architecture_and_boundaries/examples/lmx/009_microservices.lm3|quote exchange||got :int Checkout\buy(exchange := @(S\exchange), quantity := 2)
02-010|patterns/02_architecture_and_boundaries/examples/lmx/010_event_driven_architecture.lm3|audit stock sendEvent||Publisher\publish(audit := @S, stock := @S, sendEvent := @(S\sendEvent), quantity := 2)
06-058|patterns/06_async_and_messages/examples/lmx/058_thread_pool.lm3|work||PoolMessage\submit(worker0 := @S, worker1 := @S, job := 3)
06-059|patterns/06_async_and_messages/examples/lmx/059_producer_consumer.lm3|accept finish||ProducerMessage\run(consumer := @S)
06-061|patterns/06_async_and_messages/examples/lmx/061_active_object.lm3|compute accept||ClientMessage\start(service := @S, sink := @S)
06-062|patterns/06_async_and_messages/examples/lmx/062_reactor.lm3|readReady write unregister||ReactorMessage\ready(io := @S, sink := @S, fd := 3)
06-063|patterns/06_async_and_messages/examples/lmx/063_proactor.lm3|submitRead write||ProactorMessage\begin(io := @S, completionTarget := @S, sink := @S)
06-064|patterns/06_async_and_messages/examples/lmx/064_future_promise.lm3|send push size pop||FutureMessage\get(waiters := @S, replies := @S, requestId := 1, next := 2)
06-071|patterns/06_async_and_messages/examples/lmx/071_half_sync_half_async.lm3|process write||IngressMessage\received(worker := @S, frame := 3)
06-088|patterns/06_async_and_messages/examples/lmx/088_structured_concurrency.lm3|requestStopChildren finish||ScopeMessage\stopped(lifecycle := @S, result := @S, childId := 0, ok := 1, value := 5)
06-089|patterns/06_async_and_messages/examples/lmx/089_supervision_tree.lm3|reportExhausted startChild||SupervisorMessage\stopped(lifecycle := @S, template := @S, failed := 1)
06-090|patterns/06_async_and_messages/examples/lmx/090_map_reduce.lm3|add accepted||MapperMessage\map(even := @S, odd := @S, barrier := @S, value := 3)
06-109|patterns/06_async_and_messages/examples/lmx/109_request_response_ask.lm3|compute schedule rejected finished status received||AskClientMessage\start(service := @S, timer := @S, selfAddress := @S, events := @S, value := 6)
06-110|patterns/06_async_and_messages/examples/lmx/110_become_selective_stash.lm3|pump rejected finished replySeen status stopped||SelectiveMessage\work(selfAddress := @S, events := @S, requestId := 1, value := 2, mode := 0)
06-111|patterns/06_async_and_messages/examples/lmx/111_phased_message_lifecycle.lm3|drain requestChildrenClose finished requestOwnerClose status rejected value childStatus beginFlush releaseCompleted drained||PhasedParentMessage\beginStop(first := @S, second := @S, lifecycle := @S, events := @S, childId := 0, epoch := 1, ok := 1)
06-112|patterns/06_async_and_messages/examples/lmx/112_external_blocking_adapter.lm3|submit rejected finished releaseIdle closed requestOwnerClose status||BlockingClientMessage\submit(native := @S, selfAddress := @S, lifecycle := @S, events := @S, value := 4, token := 1, ok := 1)
07-067|patterns/07_state_coordination/examples/lmx/067_guarded_suspension.lm3|send push size pop||ReadyMessage\awaitValue(waiters := @S, replies := @S, requestId := 1, next := 2)
sb-S16|comparision/SBCL_comparison/source/lmx/S16.lm3|||a_tree :@ (2 (3 4));got :int Example\run(tree := a_tree)
sb-S07p|comparision/SBCL_comparison/source/lmx/procedural/S07.lm3|||a_items :@ ((2 "a") (1 "b") (2 "c") (1 "d"));got :@ Example\run(items := a_items, limit := 3)
pl-ascii|comparision/perl_comparison/source/lmx/common/ascii.lm3||c :char 'a'|got :int Ascii\letter(value := c)
lib-Application|comparision/libraries/lmx/Application.lm3|op||got :int Application\apply(operation := @(S\op), value := 2)
lib-Cycles|comparision/libraries/lmx/Cycles.lm3|iteration body||Cycles\iterate(iteration := @(S\iteration), body := @(S\body))
lib-EvalModes|comparision/libraries/lmx/EvaluationModes.lm3||a :int 3;b :int 4|got :int PreparedOps\twice(left := @a, right := @b)
lib-Capture|comparision/libraries/lmx/ProceduralCapture.lm3|binary||got :@ Curry\capture(binary := @(S\binary), first := 2)
TABLE
# P12 takes two Structures with their own fields, which the one-line table cannot say
cat > cases/stub/pl-P12.lm2 <<'W'
Base:
    width :int 80
    height :int 24
Patch:
    width :int 120
    border :int 0
ZProbe:
    return: int
    run:
        got :@ Example\run(base := @Base, patch := @Patch)
        return: 0
W
printf 'pl-P12\tcases/stub/pl-P12.lm2\tcomparision/perl_comparison/source/lmx/P12.lm3\n' >> cases/stub.tsv
