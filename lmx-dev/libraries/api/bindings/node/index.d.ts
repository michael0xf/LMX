import type { Buffer } from 'node:buffer';
export const Kind: Readonly<{ NULL: 1; BOOL: 2; INTEGER: 3; REAL: 4; TEXT: 5; BYTES: 6;
    STRUCT: 7; ARRAY: 8; LINK: 9; METHOD: 10; RESOURCE: 11; OTHER: 12 }>;
export class LmxError extends Error {
    constructor(code: number, message: string);
    readonly code: number;
}
export class Context {
    constructor(path?: string);
    abi(): number;
    close(): void;
    status(): number;
    error(): string;
    diagnostic(): Value;
    read(data: string | Uint8Array): Value;
    message(request: string | Uint8Array): Value;
    messageText(request: string | Uint8Array): string;
    create(kind: 1 | 7 | 8): Value;
    integer(x: number | bigint): Value;
    real(x: number): Value;
    bool(x: boolean): Value;
    text(s: string): Value;
    bytes(b: Uint8Array): Value;
    do(name: string, value?: Value | null, options?: Value | null): Value;
    loaderCheck(): number;
    loaderList(folder?: string | null, online?: boolean, consent?: boolean): string;
    loaderInstall(selection: string, folder?: string | null, online?: boolean,
                  consent?: boolean): {status: number, completed: number};
    loaderApply(action: string, name?: string | null, version?: string | null, folder?: string | null,
                online?: boolean, consent?: boolean): number;
}
export class Value {
    private constructor();
    release(): void;
    write(): Value;
    dumps(): string;
    kind(): number;
    count(): number;
    at(i: number): Value;
    key(i: number): Value;
    get(k: string): Value;
    nth(k: string, i: number): Value;
    asLong(): number | bigint;
    asDouble(): number;
    view(): Buffer;
    putLong(k: string, x: number | bigint): void;
    put(k: string, v: Value): void;
    append(k: string | null, v: Value): void;
    erase(i: number): void;
    bind(name: string): Value;
    invoke(args?: Value[], named?: Value | null): Value;
}
