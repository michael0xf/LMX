# Проверка матричной части — 2 декабря 2026

Проверены **все 74 позиции M001–M074** текущего каталога, **все 23 прежних
профиля backend**, их C entries/LMX bindings и **три добавленные узкие связи**.
Новая коллекция содержит 181 компонент; предметно рассмотрены девять матричных
library/build surfaces, а не все функции всех vendor-пакетов.

Вход: `LMX-2-Dec-2026-5.tar.gz`, SHA-256
`917571c5751127684ef78a0dea92e34215054fc05fdbb21a5654ffa2bde83`.
Основание изменений — текущая грамматика/семантика и уточнения автора:
отдельный lmx-link, явный @ для цельного named target, shallow copy/deep merge,
storage-copy присваивание Array, отсутствие uninit:Array и shared Array TYPE.
Устаревший selfbuild не использован как доказательство parser/runtime acceptance.

## Что исправлено

- Все 69 named CODE/catalog/entry initializer в старых профилях теперь берут
  цель через @. Operational throws копируют адреса целой throws-структуры.
- Variable operands передаются как @[]@ к существующему Array, поэтому обычное
  заполнение DATA не пытается изменить длину объявленного пустого массива.
- Mutable Tensor/Buffer/SparseMatrix/ComplexBuffer в примере создаются через
  глубокий merge; array получает @values. Tensor хранит array/access; исходная
  shape берётся из shared TYPE. Для reverse View нужен явно поставленный
  admitted provider, описанный в canonical cases; выполнения без него не заявлено.
- Из backend README удалено обещание общего batch broadcast. Требуются точные
  batch-формы; runtime-вычисленные, но полностью заданные размеры дают fixed Array.
- Добавлены узкие source-связи Gram и klib core stages и полные
  [черновики договоров](../../../core_catalog/matrix/EXTENSIONS_DRAFT.ru.md)
  M023/M043/M051. Они не увеличивают каталог операций, не регистрируют новые sys
  exports и не объявляют prepare/finish реализованными.

## Проверка математических договоров

Для каждой операции проверены форма, rank, result dtype и специализации;
для применимых групп — conjugation, требуемая обратимость/ранг, numerical cutoff,
пустые оси, изменение входов, alias и последующее присваивание результата.
Whole [*] отделён от pointwise *, правое решение сохраняет X B=A,
transpose отделён от adjoint, пороговая псевдообратная/leastSquares относятся
к явно названной эффективной A_tau. Разложения возвращают согласованные
перестановки/ориентации/размеры факторов, а zero-size результаты определены
независимо от native ограничений. Формальные S/P статусы сохранены: S означает
описанный договор, а не production implementation.

Все строки ниже перечислены без пропусков. Подробные индивидуальные замечания,
источник каждой native связи и точные hashes — в [MATRIX.json](MATRIX.json).

| ID | Операция / профиль | Статус каталога | Результат проверки |
|---|---|---|---|
| M001 | `[+]` | S | Exact shapes and admitted scalar dtype; no kI coercion; fresh result; destination assignment remains separate storage copy. |
| M002 | `[-]`, два аргумента | S | Exact shapes and admitted scalar dtype; no kI coercion; fresh result; destination assignment remains separate storage copy. |
| M003 | `[-]`, один аргумент | S | Exact shapes and admitted scalar dtype; no kI coercion; fresh result; destination assignment remains separate storage copy. |
| M004 | `[*]` | S | Rank-1 promotion/removal is explicit; exact batch-shape equality; scalar multiplication has no hidden conjugation. Existing dense/sparse kernels require layout, numeric-order and alias admission. |
| M005 | `[/]` | S | Square nonsingular solve; correct left/right equations, vector orientation and output dtype. Rectangular/singular inputs do not silently become leastSquares/pinv. Empty RHS does not waive nonsingularity. |
| M006 | `[\]` | S | Square nonsingular solve; correct left/right equations, vector orientation and output dtype. Rectangular/singular inputs do not silently become leastSquares/pinv. Empty RHS does not waive nonsingularity. |
| M007 | `[**]` | S | One integer binary-power body; q/2 truncates toward zero; no abs(MIN_INT). Negative exponent uses one solve; 0/1 special contracts preserve freshness and input demand. |
| M008 | `[=]` | S | One Boolean whole-result; shape participates; comparison follows scalar equality including NaN. No pointer-identity shortcut; inequality is the admitted equality negation. |
| M009 | `[!=]` | S | One Boolean whole-result; shape participates; comparison follows scalar equality including NaN. No pointer-identity shortcut; inequality is the admitted equality negation. |
| M010 | `inv` | S | Square nonsingular solve; correct left/right equations, vector orientation and output dtype. Rectangular/singular inputs do not silently become leastSquares/pinv. Empty RHS does not waive nonsingularity. |
| M011 | `transpose` | S | Transpose and adjoint are distinct for complex; fresh value vs explicit View kept separate; liquid hermitian/trans names are reversed relative to LMX meaning. |
| M012 | `adjoint` | S | Transpose and adjoint are distinct for complex; fresh value vs explicit View kept separate; liquid hermitian/trans names are reversed relative to LMX meaning. |
| M013 | `det` | S | Square-only determinant, permutation parity and singular/empty conventions; slogdet phase/log-magnitude avoids prior determinant product. Unpivoted liquid LU is not a generic backend. |
| M014 | `trace` | S | Square trace, ordered diagonal sum without conjugation; empty trace zero. |
| M015 | `rank` | S | SVD threshold checked in declared comparison type; effective A_tau made explicit; nullspace needs full right directions for wide A, possible ragged batch result. Full native SVD backend absent. |
| M016 | `norm` | S, векторный P | Frobenius, induced 1/inf/2 and nuclear norms distinct; vector enorm is not matrix spectral norm. Empty convention explicit; spectral variants need unprovided SVD machinery. |
| M017 | `cond` | S | 2-condition uses untruncated singular values, not pinv cutoff; k=0 undefined; square 1/inf profile states invertibility. |
| M018 | `pinv` | S | SVD threshold checked in declared comparison type; effective A_tau made explicit; nullspace needs full right directions for wide A, possible ragged batch result. Full native SVD backend absent. |
| M019 | `nullspace` | S | SVD threshold checked in declared comparison type; effective A_tau made explicit; nullspace needs full right directions for wide A, possible ragged batch result. Full native SVD backend absent. |
| M020 | `orth` | P | Proposal only: orthonormal image basis needs rank tolerance, output width and numeric domain; no full bundled adapter claimed. |
| M021 | `leastSquares` | S | Minimum-norm leastSquares contract, vector/multiple RHS, A_tau caveat and zero equations/variables are explicit. CMINPACK QR alone does not satisfy general rank-deficient minimum norm. |
| M022 | `leastSquares` с весами | P | Proposal only: weight operator/metric or constraint class must be explicit; no automatic reuse of unrelated optimization APIs. |
| M023 | `leastSquares` с регуляризацией | P | Added narrow diagonal regularization draft using existing pivoted qrfac/qform/qrsolv. d is D not D^2, original variable order, full rank of [A;D], owned scratch and separate empty handling. |
| M024 | `leastSquares` с ограничениями | P | Proposal only: weight operator/metric or constraint class must be explicit; no automatic reuse of unrelated optimization APIs. |
| M025 | `[\]`/`[/]` для структурированной матрицы | P | Structured solve retains its equation and explicit lower/upper, unit diagonal, T/H and factor admission; no generic unchecked graphics inverse fallback. |
| M026 | `slogdet` | S | Square-only determinant, permutation parity and singular/empty conventions; slogdet phase/log-magnitude avoids prior determinant product. Unpivoted liquid LU is not a generic backend. |
| M027 | `adjugate` | P | Proposal only; adjugate is not adjoint, permanent not determinant; cross starts with dimension three. No new general implementation inferred. |
| M028 | `permanent` | P | Proposal only; adjugate is not adjoint, permanent not determinant; cross starts with dimension three. No new general implementation inferred. |
| M029 | `cross` | P | Proposal only; adjugate is not adjoint, permanent not determinant; cross starts with dimension three. No new general implementation inferred. |
| M030 | `kron` | S | Kronecker shape products checked; uses existing composite-axis mapping, no hidden leading-axis broadcast. |
| M031 | `[*]` с явным сопряжением входа | S/P | Conjugation explicit. Added complex-float A^H A candidate; native double Gram conjf narrowing blocks family-wide promotion. Bilinear A^T A remains distinct. |
| M032 | Внешнее произведение `[*: ()]` | S | Outer product has no contraction and creates (m,n); no invented reduction accumulator. |
| M033 | `lu` | S | A[p,:]=LU, reduced factor dimensions and final permutation defined. Singular factorization may succeed but ordinary solve must reject unusable factors. liquid P=I cannot implement general pivoted LU. |
| M034 | `qr` | S | Reduced/full rectangular Q/R, column permutation and conjugate orthogonality explicit. CMINPACK compact reflectors/rdiag/ipvt must be converted; liquid square QR and fixed-point full-rank domains limited. |
| M035 | `lq` | P | Proposal only; LQ/RQ/QL require declared factor order and shapes, possible composition through admitted QR not an already connected backend. |
| M036 | `rq` | P | Proposal only; LQ/RQ/QL require declared factor order and shapes, possible composition through admitted QR not an already connected backend. |
| M037 | `ql` | P | Proposal only; LQ/RQ/QL require declared factor order and shapes, possible composition through admitted QR not an already connected backend. |
| M038 | `cholesky` | S | Full Hermitian/SPD check, positive real diagonal, lower/upper conventions and 0x0 defined. Native lower-triangle-only and zero/negative pivots do not prove admissibility. |
| M039 | `ldlt` | P | Proposal only: indefinite LDL needs block diagonal and permutation contract; no checked bundled backend identified. |
| M040 | `eig` | S | AV=V diag(lambda), right eigenvectors, possible complex output for real nonsymmetric A; defective eig does not imply V inverse. klib only real symmetric subset. |
| M041 | `eig` для симметричного/эрмитова типа | P | Added real-symmetric values-only core composition draft; explicit ordering, iterations, accuracy, empty case and managed workspace. q still required with cal_ev=0; native sorting counterexample recorded. |
| M042 | `eig(A; B)` | P | Generalized spectral/SVD/Schur proposals retain separate multi-factor/pair contracts; klib symmetric eig does not implement them. |
| M043 | `eigvals` | P | Added real-symmetric values-only core composition draft; explicit ordering, iterations, accuracy, empty case and managed workspace. q still required with cal_ev=0; native sorting counterexample recorded. |
| M044 | `svd` | S | SVD reduced/full dimensions, nonnegative descending singular values and V^H orientation specified; values-only is a distinct proposal, no confirmed full bundled SVD executor. |
| M045 | `svdvals` | P | SVD reduced/full dimensions, nonnegative descending singular values and V^H orientation specified; values-only is a distinct proposal, no confirmed full bundled SVD executor. |
| M046 | `svd(A; B)` | P | Generalized spectral/SVD/Schur proposals retain separate multi-factor/pair contracts; klib symmetric eig does not implement them. |
| M047 | `schur` | S | Schur unitary similarity and real quasi-triangular vs complex triangular results explicit; not an eig alias; backend absent. |
| M048 | `schur(A; B)` | P | Generalized spectral/SVD/Schur proposals retain separate multi-factor/pair contracts; klib symmetric eig does not implement them. |
| M049 | `hessenberg` | P | Hessenberg/bidiagonalization proposals require transformation factors; no generic backend inferred from symmetric tridiagonal core. |
| M050 | `bidiagonalize` | P | Hessenberg/bidiagonalization proposals require transformation factors; no generic backend inferred from symmetric tridiagonal core. |
| M051 | `tridiagonalize` | P | Added real-symmetric double A=Q T Q^T draft using ke_core_strq, with e length n-1, internal c length n, finite/orthogonality/residual checks and no implicit input mutation. |
| M052 | `polar` | P | Proposal only: polar side/rectangular contract and balance scale/permutation outputs remain unimplemented. |
| M053 | `balance` | P | Proposal only: polar side/rectangular contract and balance scale/permutation outputs remain unimplemented. |
| M054 | Обновление/понижение `cholesky` | P | Update/downdate proposals require explicit VALUE/PLACE effects and invalidation of old factor evidence, not a pure scalar Map. |
| M055 | Обновление `qr`/`lu` | P | Update/downdate proposals require explicit VALUE/PLACE effects and invalidation of old factor evidence, not a pure scalar Map. |
| M056 | Итерационные `eig`/`svd` | P | Iterative spectral proposal needs tolerance, stopping and reproducibility; liquid cgsolve is a different system solver with fixed options/status limits, not eig/SVD. |
| M057 | `exp` | S | Matrix analytic series define the function, not a required literal algorithm; zero matrix exp/cos give I, sin gives zero; empty case and finite numeric profile explicit. Scalar NNabla exp is not matrix exp. |
| M058 | `log` | S | Principal logarithm requires nonsingular input and spectral branch restriction; log(I)=0. Scalar log kernels cannot implement it. |
| M059 | `sqrt` | S | Principal and Hermitian PSD square-root profiles separated; existence and real/complex output considered; Cholesky factor is not a matrix square root. |
| M060 | `sin`, `cos` | S | Matrix analytic series define the function, not a required literal algorithm; zero matrix exp/cos give I, sin gives zero; empty case and finite numeric profile explicit. Scalar NNabla exp is not matrix exp. |
| M061 | `tan`, `cot` | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M062 | `sinh`, `cosh`, `tanh` | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M063 | `asin`, `acos`, `atan` | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M064 | `[**]` с нецелым показателем | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M065 | `sign` | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M066 | `frechet` | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M067 | Применение `exp(A)` к вектору | P | Proposal only: matrix function branches, spectra, solve domains, derivative/action profiles require explicit algorithms; no scalar math or neural-network name implies support. |
| M068 | `sylvester` | P | Proposal only: Sylvester/Lyapunov/Riccati existence, sign/discrete convention and stabilizing solution remain separate; no verified local executor. |
| M069 | `lyapunov` | P | Proposal only: Sylvester/Lyapunov/Riccati existence, sign/discrete convention and stabilizing solution remain separate; no verified local executor. |
| M070 | `riccati` | P | Proposal only: Sylvester/Lyapunov/Riccati existence, sign/discrete convention and stabilizing solution remain separate; no verified local executor. |
| M071 | `commutator` | P | Proposal compositions reuse admitted products/solve with declared evaluation/coefficient order and poles; no second low-level backend or implicit completeness claim. |
| M072 | `anticommutator` | P | Proposal compositions reuse admitted products/solve with declared evaluation/coefficient order and poles; no second low-level backend or implicit completeness claim. |
| M073 | Оценка матричного полинома | P | Proposal compositions reuse admitted products/solve with declared evaluation/coefficient order and poles; no second low-level backend or implicit completeness claim. |
| M074 | Оценка рациональной матричной функции | P | Proposal compositions reuse admitted products/solve with declared evaluation/coefficient order and poles; no second low-level backend or implicit completeness claim. |

## Все backend-профили

Каждый call/catalog/entry разрешён в существующую каноническую запись и LMX-тело.
Это статическая проверка связи. Все профили сохраняют BRIDGE_UNBOUND и runtime
NOT_RUN; production parser не заменён host-пробой.

| Профиль | Native entry | Существенное ограничение |
|---|---|---|
| `liquidFloatMul` | `matrixf_mul` / `capi_87521c170ed40a54` | float; rank2; contiguous row-major; disjoint output |
| `liquidDoubleMul` | `matrix_mul` / `capi_f7da86d9a23845db` | double; rank2; contiguous row-major; disjoint output |
| `liquidComplexFloatMul` | `matrixcf_mul` / `capi_edcdcde08c9ff7da` | float complex; rank2; row-major; complex ABI conversion; disjoint output |
| `liquidComplexDoubleMul` | `matrixc_mul` / `capi_67d2368662684c08` | double complex; rank2; row-major; complex ABI conversion; disjoint output |
| `liquidComplexFloatTranspose` | `matrixcf_hermitian` / `capi_d8dd7fe3c46e2d91` | float complex; rank2; row-major; mutable native scratch; shape swaps |
| `liquidComplexFloatAdjoint` | `matrixcf_trans` / `capi_e7fb3578f2bf1f43` | float complex; rank2; row-major; mutable native scratch; shape swaps |
| `linmathMul4` | `mat4x4_mul` / `capi_7597625fb04e8871` | float; 4x4; column-major; exact alias accepted by native temp |
| `linmathTranspose4` | `mat4x4_transpose` / `capi_8468552a2a3fa44b` | float; 4x4; column-major; source and destination disjoint |
| `cglmMul4` | `glm_mat4_mul` / `capi_a4cc7e27221a3f88` | float; 4x4; column-major; build-specific alignment and SIMD profile |
| `fixedMul` | `mf16_mul` / `capi_6cf9b89544559a6a` | Q16.16; rank2; mf16 padded row-major; inspect errors |
| `fixedQr` | `mf16_qr_decomposition` / `capi_430c6b6cd34a0b11` | Q16.16; m>=n>0; explicit reorthogonalize; inspect BOTH Q/R errors |
| `fixedSolveQr` | `mf16_solve` / `capi_3ad3cbe1f15c479f` | Q16.16; QR contract; multiple RHS; output must not alias R |
| `fixedCholesky` | `mf16_cholesky` / `capi_eeddb47ff9c38534` | Q16.16; square; validate symmetry/SPD and diagonal; inspect errors |
| `mintMatmul2` | `mt_matmul` / `capi_0a4443a4477ca02f` | verified mt_float=float build; row-major; native output mt_tensor_free |
| `utensilMatmul2` | `ut_matmul` / `capi_e277d14a04d4b4e4` | float; row-major; explicit CPU/device policy; ut_free ownership |
| `utensilMatmul3` | `ut_matmul` / `capi_e277d14a04d4b4e4` | float; [B,M,K] and [B,K,N]; contiguous; int products checked; ut_free |
| `cminpackQr` | `qrfac` / `capi_a50d792843e5bdbb` | catalogued double profile; column-major lda>=m; native int; 1-based ipvt |
| `cminpackQform` | `qform` / `capi_c2c36b97ffc4f9f5` | catalogued double; column-major; ldq and storage for requested full Q |
| `cminpackQrSolve` | `qrsolv` / `capi_1c4b0c1a60bf29d9` | catalogued double; n>0; not general A,B solve; modifies lower R |
| `cminpackEuclideanNorm` | `enorm` / `capi_a3b86c2a6774e584` | catalogued double; contiguous vector; native int count |
| `liquidSparseFloatMul` | `smatrixf_mul` / `capi_5beb434ac33243f9` | opaque native handles; ushort coordinate range; fresh output; no CSR cast |
| `liquidSparseFloatMatvec` | `smatrixf_vmul` / `capi_4e5f89fc45fc3e7f` | opaque matrix; dense contiguous float vectors; disjoint output |
| `klibSymmetricEigen` | `ke_eigen_sd` / `capi_dfbe229775c63c57` | double; square n>0; row-major scratch; eps with 1+eps>1; positive iteration limit; unchecked internal malloc blocks managed-failure guarantee; sort outputs explicitly |
| `liquidComplexFloatGramColumns` | `matrixcf_transpose_mul` / `capi_72fb0d8a790e98cd` | rank 2 m-by-n; n-by-n output disjoint from input; checked unsigned dimensions; conjugation in float only; empty shapes before native call |
| `klibSymmetricTridiagonal` | `ke_core_strq` / `capi_151dd692a6911762` | double n>0; checked int n*n; destructive row-major scratch; n-element diagonal and subdiagonal scratch with terminal zero; void return requires finite/residual validation |
| `klibTridiagonalEigen` | `ke_core_sstq` / `capi_bb652c4c124466ac` | double n>0; owned diagonal/subdiagonal and n*n Q scratch even when cal_ev=0; explicit eps and iteration limit; inspect convergence; stable sort values and paired vectors before publication |

## Исходники и фактические build surfaces

Базовая матрица targets/layout/dtypes дана в [backend README](../../../core_catalog/matrix/README.ru.md).
Проверены actual C bodies и макро-/generated-view ограничения, а не только
названия каталога. Полные версии/commits в машинной описи взяты из вложенного
SOURCES.json. В старой source-квитанции совпали 27 из 28 hashes; изменившийся
acoustic CMake прочитан в текущей редакции. Историческая квитанция не изменена.

| Компонент | Версия / commit | Существенный результат |
|---|---|---|
| `base:klib` | `97a0fcb790b43b9e5da8994f4671021fec036f19` | Real symmetric double only; core tridiagonal/eigen stages usable with managed scratch, output ordering requires correction; wrapper malloc unchecked. |
| `base:linmath` | `3eef82841046507e16a0f6194a61cee2eadd34b3` | Generated C99 header; column-major float 4x4; mul temp permits exact alias, transpose needs separate output. |
| `extras:cglm` | `888aca08d5bdf38e873ec23d6cac42d7f23a669c` | Actual Call API vs inline ABI, small float matrices, alignment and layout constraints; unchecked graphics inverse is not generic solve. |
| `acoustic:liquid_dsp` | `10041f70cebbe3b97887e75bb41e48b73dda1b23` | Four dense numeric families, exact T/H reversal, unpivoted LU, square QR, ignored singular statuses, complex Gram and double narrowing; sparse float/GF(2) domains. |
| `tensors:utensil` | `e6e77dd4eef2c5e9df336c2aa629096dc3ffa143` | Selected CPU-only generated view; float rank2/equal-batch rank3; no full generic broadcast or Metal claim. |
| `tensors:mint` | `8002e1adf8cfbe3b1886b8b69b924a768e3a9705` | Selected tensor-only generated view; rank2 float matmul, contiguous storage; native rank1 and BLAS options not silently imported. |
| `numeric_extra:libfixmatrix` | `a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b` | Q16.16, default dimension limit 8, padded row-major ABI, error bitmask, full-column-rank QR and prepared Q/R solve. |
| `numeric_extra:cminpack` | `49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c` | Actual double, int dimensions, column-major Householder QR, separate rdiag and 1-based ipvt; regularized qrsolv is not general minimum-norm SVD. |
| `nnabla_c_runtime:nnabla_c_runtime` | `8ca090d0ca3e1bf36beec897bde83872ff8f438d` | Actual BatchMatmul/MatrixDiag implementations; output accumulation, destructive transpose and batch-product-only admission; Cholesky symbols are UNIMPLEMENTED stubs. |

## Выполненные native-проверки

Новый [runner](../../../core_catalog/matrix/validation/run_review_20261202.py)
собрал 16 выбранных C translation units текущего архива с C99,
`-pedantic-errors -O0 -ffp-contract=off`. [Квитанция](../../../core_catalog/matrix/validation/review_20261202.json)
содержит точные argv, compiler version, hashes и фактические результаты.

| Случай | Что наблюдено |
|---|---|
| Complex-float Gram | AᴴA верен на невещественном примере; AᵀA отличается |
| Double Gram | conjf сужает операнд; x=1+2⁻³⁰ даёт x вместо x² |
| Real symmetric tridiagonal | Проверена реконструкция Q T Qᵀ и terminal zero |
| Values-only klib | Native порядок [2,1,3] воспроизведён; отдельная сортировка даёт [1,2,3] |
| CMINPACK regularized LS | Pivot [2,1], d в исходном порядке, X=[1,1] и стационарность |
| NNabla первый вызов | Верный float product при предварительно нулевом output |
| NNabla повтор | Без reset результат удваивается; с reset снова правильный |
| NNabla transpose | Изменение input buffer воспроизведено |
| NNabla batch admission | (2,3) и (3,2) приняты по равенству произведений |

Итого **12/12 ожидаемых наблюдений**. Несколько строк таблицы объединяют два
отдельных случая. PASS у контрпримера означает воспроизведённое ограничение,
а не исправленный vendor или полный допуск backend.

## Что осталось черновиком

Связанный production LMX parser/translator/runtime, C-shim bridge, prepare/finish
и широкий численный диапазон не запускались. CMake executable отсутствует;
это selected-source build, не полная штатная сборка всех targets. Старый
12-case receipt 2026-11-28 остаётся отдельным историческим результатом.

Для общего SVD/Schur/pinv/nullspace/general eig и матричных аналитических
функций полного проверенного исполнителя в этих surfaces не найдено.
Встроенные scalar/NN exp/log, nonlinear MINPACK и liquid cgsolve эти договоры
не заменяют. Предлагаемые ограниченные расширения обрабатывают пустые формы,
output type, lifetime, diagnostics и array destination через общий договор.
Третьесторонние исходники и selfbuild не изменялись.
