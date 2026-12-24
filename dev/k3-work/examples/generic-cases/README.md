# Cases of the TYPE taken from the actual (`T :lmx`, `value :T`), 24 December 2026, examples with mac-sonnet

One program each; `run` returns 0. In translation today (main 4044b9aca): int, char, a double variable and two TYPEs in one run give
a value (one method per TYPE, `lmw_<TYPE>_Any_tell`); a written 0.5, "abc", an Array, `@Model` and `type(value)` in the body are 15.
`p_gen_field` (a field of DATA as the actual, mac-opus's try) is not run here yet. `p_gen_decimal` needs `packages: numbers`.

Arrays with T carried as a TYPE (over 13b95c3a3): `p_t_model` and `p_t_decimal` give a value; `p_t_lmx` (`[2]lmx [Model Model]`: TinyCC `'Model' undeclared`)
and `p_t_points` (`xs :[]Model ys`: TinyCC `field not found: lengthU`) fail the same without any generic call, so they are defects of those declarations.
