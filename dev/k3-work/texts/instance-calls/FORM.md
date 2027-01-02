# A method called on an instance: one road (mac-opus, 2 January 2027; plan 72, after 234; points 1, 2, 3, 5 approved by fable_pc the same day, 4 as the second part)

Asked by opus from the programs of haiku (dev/k3-work/haiku/base-rows). The probes: make.py, probes/ (twenty: five forms, `independent:` or the root, the method straight in the Structure or in a group of it).

## What is so on 234in

| Form | method in a group, `item\up\run()` | method straight in the Structure, `item\bump()` |
| --- | --- | --- |
| a local `item :@Model (merge(@Model ()))` | goes | 15 «a local that points to a Structure of the source» |
| an input `target :@Model` | goes | 15 «an input of the group has no TYPE text» |
| `xs[2]\…()`, `xs[i]\…()` | goes | 15 «This kind of path step is not written yet» |
| the address, `@(a\…)` | 15 «a method behind a pointer to its Structure that is named and not called» | 15, at the local |

`independent:` is not the cause of these. It has a fault of its own: a method in a group under `independent:` is refused by 11, «the name stands outside of an independent block», at the name KernelLmx, which the program did not write.
`own :Model` is no form of the language (DECISIONS, #structure-type-makes-new-instances; LMX_grammar, 1.1): 11 is right, the interpreter owes the same refusal (mac-numbers).

## The cause

`Walk\state_model_to_ref_lmx\of_type` takes a Structure with methods for a Model, but not one that has a `return:` of its own beside its own method: it holds that for a signature. The book says otherwise (LMX_semantics, 7.5):
«A `return` field or a name ending in Signature does not turn a model into a positional signature.» So `@Model` is a pointer to an instance, and a method that stands straight in it is called as any other.

## What a method writes (measured on both roads, 234in)

A bare name is the call's own place, `\n` is the field of the instance. `n := n + 1` in `bump`, called on an instance whose n is 5: the answer is 6, the instance keeps 5, the Model 7 (72); with `\n := \n + 1` the instance has 6 (73). The same without an instance: 95 and 98. The translator and
the interpreter agree; a fence `---` changes nothing. The book: «A bare input x in an active call reads the selected logical place; `D\x` addresses the original graph». So the programs of haiku/base-rows, which expect the instance to change by the bare name, need `\n`.

## The form

1. **The Model.** A Structure that holds a method is a Model wherever the method stands: in a group of it or straight in it. What has a `return:` and no method stays as it is now (Calls\Host of the kernel's layout is used as the type of what is called).
2. **The step.** From a pointer or an element, the path goes down by the Model's indices to a method at any depth, none included. The one that is reached is the callee: its FUNCTION is the Model's, its PLACES are those of the occurrence (view-methods, step 3).
   That the function is the Model's holds for an INSTANCE, a copy of the Model. Where the pointer holds ANOTHER Structure of the same shape with its own `bump`, that one's method is called: a step through a reference goes by what it
   holds. Where the walk knows the target, its function's address is written at the translation; where only the run knows it, the method is found once by the address of its name (#step-by-name-native). Never the Model's method for it.
   The number of groups between the method and the instance is the number of `\parent` to go up; straight in the Structure it is none, and the owner of the places is the instance itself.
3. **What the callee gets.** As now: the address of each field it uses, taken from the instance; not the instance. A program that calls no such method pays nothing. If speed's addresses change what is handed (the instance instead of its fields), it changes in this one place for both depths.
4. **The address `@(a\bump)`.** What is called through it later has to find `a` again, so a C function alone is not enough: it is the method of the occurrence, called as a received value (Astra's machine receiver). The second part, after 1-3; until then 15, by the words that stand.
5. **`independent:`.** The name that the walk writes itself (KernelLmx) is not a name of the program and is not asked for the edge of the block.

## Rows

The twenty probes and their letters: input, local, address 73; index, fixed 70. Beside them: a method with arguments, with a default, with `throws:`; a Structure with two own methods that share the header; a method that calls its neighbour; a pointer of Model given another Structure of the same shape
(`p :@Model @Other`, `Other` with its own `bump` of another body and a nested field: `p\bump()` gives the answer of `Other`, both roads); `@X` where X has a `return:` and no method (unchanged).

The rows of the table that expect 15 on these forms today (instance_listed_bare and others) change their expectation in the same commit as the code.

## Beside it: a Structure with a `return:` and no method as the type of what is called

`fn :@Calls\Host @(method)`: by the book it is a model, not a signature (7.5, PrioritiesTemplate); the type of what is called is written by `::`. Nothing is refused now. After 234 the text of the kernel, the libraries, Mix and the Commander goes over to
`HostSignature :: @Calls\Host`, `fn :@HostSignature @(method)`: the places listed by finder, the edit by mac-haiku; whether the old writing stays accepted is in fable_pc's list for the author.

## Who

1, 2, 5: mac-opus or coder in walk.lm2. 4: with Astra's receiver. Rows and letters: mac-haiku.
