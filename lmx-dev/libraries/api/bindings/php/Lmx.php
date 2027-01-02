<?php
declare(strict_types=1);

namespace LMX;

use FFI;
use FFI\CData;
use InvalidArgumentException;
use LogicException;
use RangeException;
use WeakMap;

final class Error extends \RuntimeException {}

final class Kind {
    public const NIL=1, BOOL=2, INTEGER=3, REAL=4, TEXT=5, BYTES=6,
        STRUCT=7, ARRAY=8, LINK=9, METHOD=10, RESOURCE=11, OTHER=12;
}

/** Values keep their context alive. Closing it invalidates any surviving values. */
final class Context {
    private FFI $api;
    private ?CData $ctx = null;
    private WeakMap $live;
    private function __clone() {}

    public function __construct(?string $path = null) {
        $path ??= getenv('LMX_LIBRARY') ?: '';
        if ($path === '') throw new InvalidArgumentException('Specify a library or set LMX_LIBRARY');
        $this->live = new WeakMap();
        $this->api = FFI::cdef(file_get_contents(__DIR__.'/abi.h'), $path);
        if ($this->abi() !== 1) throw new Error('LMX ABI 1 required');
        $this->ctx = $this->api->lmx_open(1);
        if ($this->ctx === null) throw new Error('Cannot open LMX');
    }
    public function __destruct() {
        try { $this->close(); } catch (Error $e) {} // Explicit close reports shutdown errors.
    }
    public function close(): void {
        if ($this->ctx === null) return;
        foreach ($this->live as $value => $handle) $this->api->lmx_release($handle);
        $this->live = new WeakMap();
        $this->check($this->api->lmx_close($this->ctx));
        $this->ctx = null;
    }
    private function pointer(): CData {
        return $this->ctx ?? throw new LogicException('Closed LMX context');
    }
    private function check(int $code): void {
        if ($code !== 0) throw new Error($this->error(), $code);
    }
    private function own(?CData $p): Value {
        if ($p === null) throw new Error($this->error(), $this->status());
        $v = new Value($this);
        $this->live[$v] = $p;
        return $v;
    }
    /** @internal */
    public function release(Value $v): void {
        if (isset($this->live[$v])) {
            $this->api->lmx_release($this->live[$v]);
            unset($this->live[$v]);
        }
    }
    private function ref(Value $v): CData {
        return $this->live[$v] ?? throw new LogicException('Released or foreign LMX value');
    }
    private function optional(?Value $v): ?CData { return $v === null ? null : $this->ref($v); }
    private function key(string $k): string {
        if (str_contains($k, "\0")) throw new InvalidArgumentException('NUL in C string');
        return $k;
    }
    private function index(int $i): int {
        if ($i < 0) throw new RangeException('Negative index');
        return $i;
    }
    private function asLong(int $x): int {
        if (FFI::sizeof($this->api->new('long')) === 4 && ($x < -2147483648 || $x > 2147483647))
            throw new RangeException('Outside C long range');
        return $x;
    }
    public function abi(): int { return $this->api->lmx_abi(); }
    public function status(): int { return $this->api->lmx_status($this->pointer()); }
    public function error(): string { return $this->api->lmx_error($this->pointer()); }
    public function diagnostic(): Value { return $this->own($this->api->lmx_diagnostic($this->pointer())); }
    public function read(string $s): Value { return $this->own($this->api->lmx_read($this->pointer(), $s, strlen($s))); }
    public function message(string $s): Value { return $this->own($this->api->lmx_message($this->pointer(), $s, strlen($s))); }
    public function messageText(string $s): string {
        $reply = $this->message($s);
        try { return $reply->dumps(); } finally { $reply->release(); }
    }
    public function create(int $kind): Value { return $this->own($this->api->lmx_new($this->pointer(), $kind)); }
    public function integer(int $x): Value { return $this->own($this->api->lmx_long($this->pointer(), $this->asLong($x))); }
    public function real(float $x): Value { return $this->own($this->api->lmx_double($this->pointer(), $x)); }
    public function bool(bool $x): Value { return $this->own($this->api->lmx_bool($this->pointer(), (int)$x)); }
    public function text(string $s): Value { return $this->own($this->api->lmx_text($this->pointer(), $s, strlen($s))); }
    public function bytes(string $s): Value { return $this->own($this->api->lmx_bytes($this->pointer(), $s, strlen($s))); }
    public function operation(string $name, ?Value $value = null, ?Value $options = null): Value {
        return $this->own($this->api->lmx_do($this->pointer(), $this->key($name), $this->optional($value), $this->optional($options)));
    }
    public function loaderCheck(): int { return $this->api->lmx_loader_check(); }
    public function loaderList(?string $folder=null, bool $online=false, bool $consent=false): string {
        if ($folder !== null) $this->key($folder);
        $n = $this->api->new('size_t');
        $rc = $this->api->lmx_loader_list($folder, (int)$online, (int)$consent, null, 0, FFI::addr($n));
        if ($rc || !$n->cdata) throw new Error('Cannot read module catalogue', 14);
        $buffer = $this->api->new('char[' . $n->cdata . ']');
        if ($this->api->lmx_loader_list($folder, 0, 0, $buffer, $n->cdata, FFI::addr($n)))
            throw new Error('Cannot retrieve module catalogue', 14);
        return FFI::string($buffer, $n->cdata - 1);
    }
    public function loaderInstall(string $selection, ?string $folder=null, bool $online=false, bool $consent=false): array {
        if ($folder !== null) $this->key($folder);
        $completed = $this->api->new('size_t');
        $rc = $this->api->lmx_loader_install($this->key($selection), $folder, (int)$online, (int)$consent,
                                             FFI::addr($completed));
        return ['status' => $rc, 'completed' => $completed->cdata];
    }
    public function loaderApply(string $action, ?string $name=null, ?string $version=null,
                                ?string $folder=null, bool $online=false, bool $consent=false): int {
        foreach ([$action, $name, $version, $folder] as $s) if ($s !== null) $this->key($s);
        return $this->api->lmx_loader_apply($action, $name, $version, $folder, (int)$online, (int)$consent);
    }

    /** @internal Value delegates here so pointers never leave the context. */
    public function scalar(Value $v, string $operation): int|float {
        $type = match ($operation) {
            'lmx_kind'=>'int', 'lmx_count'=>'size_t', 'lmx_as_long'=>'long', 'lmx_as_double'=>'double'
        };
        $out = $this->api->new($type);
        $this->check($this->api->$operation($this->ref($v), FFI::addr($out)));
        return $out->cdata;
    }
    public function view(Value $v): string {
        $p = $this->api->new('void *');
        $n = $this->api->new('size_t');
        $this->check($this->api->lmx_view($this->ref($v), FFI::addr($p), FFI::addr($n)));
        return $n->cdata ? FFI::string($this->api->cast('char *', $p), $n->cdata) : '';
    }
    public function write(Value $v): Value { return $this->own($this->api->lmx_write($this->ref($v))); }
    public function at(Value $v, int $i): Value { return $this->own($this->api->lmx_at($this->ref($v), $this->index($i))); }
    public function keyAt(Value $v, int $i): Value { return $this->own($this->api->lmx_key($this->ref($v), $this->index($i))); }
    public function get(Value $v, string $k): Value { return $this->own($this->api->lmx_get($this->ref($v), $this->key($k))); }
    public function nth(Value $v, string $k, int $i): Value {
        return $this->own($this->api->lmx_nth($this->ref($v), $k, strlen($k), $this->index($i)));
    }
    public function putLong(Value $v, string $k, int $x): void {
        $this->check($this->api->lmx_put_long($this->ref($v), $this->key($k), $this->asLong($x)));
    }
    public function put(Value $v, string $k, Value $x): void {
        $this->check($this->api->lmx_put($this->ref($v), $this->key($k), $this->ref($x)));
    }
    public function append(Value $v, ?string $k, Value $x): void {
        $this->check($this->api->lmx_append($this->ref($v), $k === null ? null : $this->key($k), $this->ref($x)));
    }
    public function erase(Value $v, int $i): void {
        $this->check($this->api->lmx_erase($this->ref($v), $this->index($i)));
    }
    public function bind(Value $v, string $name): Value {
        return $this->own($this->api->lmx_bind($this->ref($v), $this->key($name)));
    }
    public function invoke(Value $v, array $args, ?Value $named): Value {
        $argc = count($args);
        $argv = $argc ? $this->api->new("lmx_val *[$argc]") : null;
        foreach (array_values($args) as $i => $arg) $argv[$i] = $this->ref($arg);
        return $this->own($this->api->lmx_invoke($this->ref($v), $argc, $argv, $this->optional($named)));
    }
}

final class Value {
    private function __clone() {}
    /** @internal Obtain a Value through a Context. */
    public function __construct(private Context $ctx) {}
    public function __destruct() { $this->release(); }
    public function release(): void { $this->ctx->release($this); }
    public function kind(): int { return $this->ctx->scalar($this, 'lmx_kind'); }
    public function count(): int { return $this->ctx->scalar($this, 'lmx_count'); }
    public function asLong(): int { return $this->ctx->scalar($this, 'lmx_as_long'); }
    public function asDouble(): float { return $this->ctx->scalar($this, 'lmx_as_double'); }
    public function view(): string { return $this->ctx->view($this); }
    public function write(): self { return $this->ctx->write($this); }
    public function dumps(): string {
        $text = $this->write();
        try { return $text->view(); } finally { $text->release(); }
    }
    public function at(int $i): self { return $this->ctx->at($this, $i); }
    public function key(int $i): self { return $this->ctx->keyAt($this, $i); }
    public function get(string $k): self { return $this->ctx->get($this, $k); }
    public function nth(string $k, int $i): self { return $this->ctx->nth($this, $k, $i); }
    public function putLong(string $k, int $x): void { $this->ctx->putLong($this, $k, $x); }
    public function put(string $k, self $x): void { $this->ctx->put($this, $k, $x); }
    public function append(?string $k, self $x): void { $this->ctx->append($this, $k, $x); }
    public function erase(int $i): void { $this->ctx->erase($this, $i); }
    public function bind(string $name): self { return $this->ctx->bind($this, $name); }
    public function invoke(array $args = [], ?self $named = null): self { return $this->ctx->invoke($this, $args, $named); }
}
