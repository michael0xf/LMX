# PHP · LMX ABI 1

Use PHP 8.1 or newer with the FFI extension. Set `LMX_LIBRARY` to the
absolute path of the Embedded shared library. In this directory run
`php -d ffi.enable=true test.php` to enable FFI for that CLI process.

~~~php
<?php
declare(strict_types=1);
require __DIR__.'/Lmx.php';
$c = new LMX\Context();
try {
    $doc = $c->read("count: 0\n");
    $doc->putLong('count', 1);
    echo $doc->dumps();
    echo $c->messageText(<<<'LMX'
    message:
        id: "list-1"
        limit: 7200000
        expression:
            invoke:
                method: "tools/list"

    LMX);
} finally { $c->close(); }
~~~

Make sequential calls with one context to preserve actor state. The optional
`limit` in milliseconds can only raise the actor limit. `messageText` copies
the UTF-8 reply and releases its temporary values. Use `message` for access
to individual fields. Destructors release values and `close` releases any
that remain. `release` frees a value early. `view` copies a binary string.
Positions and occurrences start at zero.

Use `operation`, `bind` and `invoke` for native operations and attached
methods. Pass `null` to omit an argument and `$c->create(LMX\Kind::NIL)` for
an explicit LMX null. `loaderCheck` and `loaderApply` return loader exit codes.
