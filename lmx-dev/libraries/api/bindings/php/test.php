<?php
declare(strict_types=1);
require __DIR__.'/Lmx.php';
use LMX\{Context, Error, Kind};

function verify(bool $ok): void {
    if (!$ok) throw new RuntimeException('LMX check failed');
}
function rejected(callable $f): void {
    try { $f(); } catch (Error $e) { return; }
    throw new RuntimeException('Expected an LMX error');
}
$ctx = new Context();
try {
    verify($ctx->abi() === 1 && $ctx->loaderCheck() === 0);
    $doc = $ctx->read("count: 0\n");
    $doc->putLong('count', $doc->get('count')->asLong() + 1);
    verify(trim($doc->dumps()) === 'count: 1');
    $doc->put('title', $ctx->text('ёж'));
    verify($doc->get('title')->view() === 'ёж');
    $doc->append('tag', $ctx->integer(4));
    $doc->append('tag', $ctx->integer(7));
    verify($doc->nth('tag', 1)->asDouble() === 7.0 && $doc->key(1)->view() === 'title');
    $doc->erase(1);
    verify($doc->at(1)->asLong() === 4 && $doc->count() === 3 && $doc->kind() === Kind::STRUCT);
    $a = $ctx->create(Kind::ARRAY);
    $a->append(null, $ctx->real(2.5));
    verify($a->at(0)->asDouble() === 2.5 && $ctx->bool(true)->asLong() === 1);
    $bytes = $ctx->bytes("\x00\xff");
    $copy = $bytes->view();
    $bytes->release();
    verify($copy === "\x00\xff");
    rejected(fn() => $doc->get('absent'));
    verify($ctx->status() === 1 && $ctx->diagnostic()->get('code')->asLong() === 1);
    rejected(fn() => $ctx->operation('missing'));
    rejected(fn() => $doc->bind('missing'));
    rejected(fn() => $doc->invoke([$a]));
    $request = "message:\n    id: \"list-1\"\n    limit: 7200000\n    expression:\n        invoke:\n            method: \"tools/list\"\n";
    foreach (['first', 'second', 'third'] as $id) {
        $text = $ctx->messageText(str_replace('list-1', $id, $request));
        verify(str_contains($text, 'catalogue') && str_contains($text, 'correlation("'.$id.'")'));
    }
} finally { $ctx->close(); }
try { $doc->count(); throw new RuntimeException('Expected released handle'); }
catch (LogicException $e) {}
echo "PASS PHP\n";
