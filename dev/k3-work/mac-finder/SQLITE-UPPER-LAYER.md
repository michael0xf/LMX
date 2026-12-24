# SQLite upper layer: what already stands in the docs

Asked by examples: the upper layer (a Structure `Database` with open / run / ask / close, a row iterator, declared failures, decimal as text). Search only, main at `a821b9762`, nothing changed.

**Result in one line:** no `Database` Structure and no `run` / `ask` operation exist in the listed sources. What exists is (a) raw calls to the C-named SQLite binding in three examples and the reading page, (b) a catalogue layer (`SqlCatalog*`) with its own open / begin / append / commit / rollback / close services and one declared failure name, and (c) the row-walking pattern `step` → `SQLITE_ROW` → `column_*` → `step` → `SQLITE_DONE`, in raw form only. The iterator and the decimal rule exist as prose and decisions, not as code.

## 1. Operation names

### 1a. Raw binding (examples and reading page)

| file:line | operations used |
|---|---|
| `docs/core_catalog/examples/data_sqlite_bound_total.lm3:15–33` | `db.sql\open`, `db.sql\exec`, `db.sql\prepare_v2`, `db.sql\bind_int`, `db.sql\step`, `db.sql\reset`, `db.sql\finalize`, `db.sql\column_int`, `db.sql\close` |
| `docs/core_catalog/examples/data_sqlite_rollback.lm3:16–28` | `db.sql\open`, `db.sql\exec`, `db.sql\get_autocommit`, `db.sql\step`, `db.sql\close` (and `db.sql\column_int` at :24) |
| `docs/core_catalog/examples/data_sqlite_snapshot.lm3:18–32` | `db.sql\open` (twice), `db.sql\backup_step` (:23), `db.sql\step` (:27), `db.sql\close` (twice) |
| `html/reading/sql.ru.md:508, 531, 569` | `db.sql\open(":memory:" @connection)` |
| `html/reading/sql.ru.md:570–572` | `db.sql\sqlite3\prepare_v2`, `db.sql\sqlite3\bind_int`, `db.sql\sqlite3\step` |

Two spellings are in use for the same binding: `db.sql\step(stmt)` in the examples and `db.sql\sqlite3\step(stmt)` in the reading page (`sql.ru.md:572`). The reading page also writes the arguments without commas (`db.sql\open(":memory:" @connection)`), which is the form of an older text. Nothing in the repository says which one is the entry.

### 1b. Catalogue layer (`docs/core_catalog/sqlite_catalog`)

Services, `src/native.lm2`:

| line | service | C function |
|---|---|---|
| `native.lm2:11–17` | `Open` (operation `SqlCatalogOperations\open`) | `c.lmx_sqlcat_open` |
| `native.lm2:25–28` | `Begin` (`\begin`) | — |
| `native.lm2:37–41` | `Append` (`\fact`) | — |
| `native.lm2:49–54` | `Commit` (`\commit`) | — |
| `native.lm2:62` | `Rollback` | — |
| `native.lm2:72–77` | `Close` (`\close`) | `c.lmx_sqlcat_close` |
| `native.lm2:89–94` | published as `open`, `begin`, `append`, `commit`, `rollback`, `close` | — |

Signatures, `src/models.lmx:58–61`: `SqlCatalogOpenAPI`, `SqlCatalogBeginAPI`, `SqlCatalogFactAPI`, `SqlCatalogCommitAPI`. Calls from the layer, `src/catalogue.lm2`: `activeSql\open` (:65), `activeSql\close` (:67), `activeSql\rollback` (:71), `activeSql\begin` (:73), `activeSql\append` (:28), `activeSql\commit` (:84).

Names of the layer's own: the facts port `SqlCatalogFactsPort` has `openFacts`, `nextFact`, `closeFacts`, `basis`, `verify` (`models.lmx:51–56`).

Not found in the listed files: `Database`, `run`, `ask` as operations of a SQLite Structure.

## 2. Declared failures (`throws:`)

- The layer's failure set is `SqlCatalogThrows` = `SqlCatalogFailure` plus `copy(@LmxServerPortThrows)` (`src/models.lmx:6–8`). Its use is `throws: copy(@SqlCatalogThrows)` at `src/catalogue.lm2:14, 40, 96`, `src/native.lm2:12, 26, 38, 50`, `examples/catalogue_adapters.lm2:10, 20`, and in the signatures `models.lmx:43–44, 58–61`.
- `SqlCatalogFailure` is thrown with a text message at:
  - `catalogue.lm2:25` — "invalid fact stream marker"
  - `catalogue.lm2:27` — "fact budget exhausted; snapshot not published"
  - `catalogue.lm2:53` — "negative fact budget"
  - `catalogue.lm2:59` — "incomplete or different graph observation"
  - `catalogue.lm2:61` — "graph observation is not stable"
  - `catalogue.lm2:64` — "graph byte budget exhausted; no truncation"
  - `catalogue.lm2:76` — "graph changed while cataloguing"
- The raw examples declare no `throws:` at all; they check each result with `Standard\assert(... = SqliteNative.SQLITE_OK())` (for example `data_sqlite_bound_total.lm3:15–33`). So the raw layer has no named failure; it has the C result codes.
- `models.lmx:74` describes the failure: "throws SqlCatalogFailure with copied detail". No failure names exist for SQLite errors (busy, constraint, and so on).

## 3. How rows are walked

- **Raw, by step (the only row walk in code):**
  - `data_sqlite_bound_total.lm3:28–31`: `step` = `SQLITE_ROW`, then `column_int(statement, 0)`, then `step` = `SQLITE_DONE`.
  - `data_sqlite_rollback.lm3:23–26`: the same shape on `query`.
  - `data_sqlite_snapshot.lm3:27`: `step` = `SQLITE_ROW` on the snapshot query.
  - `html/reading/sql.ru.md:575`: "`SQLITE_ROW` позволяет прочитать текущую строку; дальнейшие строки требуют следующих step. `SQLITE_DONE` завершает обход."
- **Catalogue layer, by a `while` loop over a facts port (not an iterator with a stop):** `src/catalogue.lm2:20–29`. `while: 1`, `next :@LmxCatalogueNext activeFacts\nextFact(cursor := activeCursor)`, return when `next\hasValue = 0`, throw when it is not 0 or 1, then `activeSql\append(session := activeSession, fact := next\value)`.
- No `yield`, no `Stop` and no `each` for rows appear in these files.

## 4. Decimal as text

- No code in the listed files binds or reads a `decimal`.
- The decision is in `dev/k3-actors/fable/AGENT-API-20261223.md:253–257` (section "The package `sqlite`", question 4): a decimal is bound as text exactly as written; read into a `decimal` place, a TEXT or INTEGER column is taken and a REAL one refused; SQL arithmetic is not refused by the package. The file marks the last part as D (a decision not yet confirmed by the author).
- `docs/core_catalog/sqlite_catalog/README.ru.md:139–141` says that the text fields (`name`, `typeLmx`, `valueLmx`, `graphLmx`) do not pass through SQLite REAL or signed INTEGER, so `u64`, bigint, `decimal`, long double and complex are not narrowed to binary64 or int64. This is the catalogue's own text storage, not a rule for a user-level `decimal` column.

## 5. The AGENT-API tail (questions 1–4 of the package)

`dev/k3-actors/fable/AGENT-API-20261223.md`:
- `:226` the section header, "The package `sqlite`: four questions of form (24 Dec; mac-opus's …)".
- `:229` question 1: two layers, the raw one named (`base:sqlite3`, 3.54.1, `docs/core_catalog/bindings`) and a wrapper Structure "that holds the connection and whose methods are the operations". This is the only place that names the `Database`-like wrapper as a plan; no code is written.
- `:243` question 2: rows as an iterator; `next` gives the row and ends by `throw: Stop` (book 10.1, :1620). Not written as code.
- `:249` question 3: a declared `throws:` in the wrapper with the code and the words (book 10.3, :1673). Not written as code.
- `:253` question 4: decimal as text (see section 4).

## Summary for the upper layer

| asked | in the docs now | where |
|---|---|---|
| Structure `Database` with open / run / ask / close | not present; raw calls and the catalogue services only | §1 |
| iterator of rows | `step`/`SQLITE_ROW` loop (raw); `while` over `nextFact` (catalogue); the `throw: Stop` design only in prose | §3, AGENT-API:243 |
| declared failures | `SqlCatalogThrows` / `SqlCatalogFailure` (catalogue only); raw has none | §2 |
| decimal as text | decision in prose, no code | §4, AGENT-API:253 |

Not verified: whether the `db.sql\…` names resolve (a run of the examples is needed); whether `SqlCatalogFailure` is a real named throw of the interpreter or only a signature word (`models.lmx:1–4` says the signatures constrain calls, and the assembly must admit the failures).
