<?php
declare(strict_types=1);
require __DIR__.'/Lmx.php';

$ctx = new LMX\Context();
try {
    $doc = $ctx->read("pages: 41\n");
    $doc->putLong('pages', $doc->get('pages')->asLong() + 1);
    $output = trim($doc->dumps());
    if ($output !== 'pages: 42') throw new RuntimeException($output);
    try {
        $ctx->messageText(<<<'LMX'
            message:
                id: "compact"
                expression:
                    invoke:
                        method: "tools/list"
            LMX);
        throw new RuntimeException('Unexpected tools/list reply');
    } catch (LMX\Error $e) {
        if ($e->getCode() !== 12) throw $e; // LMX_UNAVAILABLE
    }
    echo $output, "\n";
} finally {
    $ctx->close();
}
