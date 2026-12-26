# The tag that carries a longjmp (the C tag of the WebAssembly exception-handling tool conventions): wasi-sdk has it in libsetjmp, the libc of zig does not.
	.globl	__c_longjmp
	.tagtype	__c_longjmp i32
__c_longjmp:
