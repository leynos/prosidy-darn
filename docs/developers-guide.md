# Prosidy Darn developers' guide

This guide is for maintainers implementing Prosidy Darn. The source of truth
for product and architecture decisions remains
[docs/prosidy-darn-technical-design.md](prosidy-darn-technical-design.md), and
the delivery order remains [docs/roadmap.md](roadmap.md).

It is also the developer-facing companion to the users' guide and records how
repository quality gates are expected to run before changes are committed.

## Local environment

Build the development environment with:

```bash
make build
```

The Makefile uses `uv` for virtual environment creation, dependency
installation, and tool execution. The repository targets Python 3.14, and the
quality gates assume the shared `uv` and Cargo caches supplied by the agent
host.

The package builds native wheels with maturin and PyO3. The Rust workspace
lives under `rust/`, and the extension crate is `rust/prosidy-darn-rs`.
`rust-toolchain.toml` at the repository root pins the dated nightly
`nightly-2026-11-13` with the `rustfmt` and `clippy` components. It sits at the
root, not under `rust/`, because the Makefile and the commands below run
`cargo` from the root with `--manifest-path`, and `rustup` selects the
toolchain from the working directory. Install it with:

```bash
rustup toolchain install nightly-2026-11-13 \
  --component rustfmt --component clippy
```

Dependabot's `rust-toolchain` entry proposes each new nightly as a pull
request. The crate is `publish = false`, so it declares no MSRV, and Cranelift
stays off because it gains nothing on a crate this small. CI installs Nixie and
Merman with the shared `install-nixie` action, which downloads prebuilt,
verified Merman release assets, so no Rust toolchain is needed for them.
maturin's version is written only in `pyproject.toml`, in
`[build-system] requires` (which the wheel workflow reads) and in the `dev`
dependency group; `tests/test_maturin_build.py` checks that the two agree. It
also checks that the PyO3 version in `rust/prosidy-darn-rs/Cargo.toml` matches
`rust/Cargo.lock`, and builds a native wheel when the local toolchain supports
it. When a dependency bump changes the wheel's layout or metadata, regenerate
the snapshot with:

```bash
uv run pytest tests/test_maturin_build.py::test_maturin_wheel_build_summary \
  --snapshot-update
```

Commit the updated `tests/__snapshots__/test_maturin_build.ambr` file with the
dependency change.

The native-wheel test stores Cargo artefacts under `target/maturin-wheel-tests`
and reuses one build for the snapshot and installed extension checks. Its
900-second timeout allows the build to wait for the shared Cargo package-cache
lock and compiler admission slots.

## Development overview

Phase 1 establishes contracts before feature work depends on them. Keep changes
small, gated, and aligned with the roadmap task being implemented. When a task
settles a design decision, update the technical design or the relevant
Architectural Decision Record (ADR) in the same change.

User-facing behaviour belongs in [docs/users-guide.md](users-guide.md).
Maintainer-only conventions belong in this guide or in a component architecture
document once that component exists.

## Hexagonal package layout

Prosidy Darn uses hexagonal architecture: domain code sits at the centre,
application services orchestrate use cases, and adapters connect the system to
the outside world.

The planned package layout is:

- `prosidy_darn.domain.index`: Unicode source indexing and offset conversion.
- `prosidy_darn.domain.ranges`: source range types, merging, and validation.
- `prosidy_darn.domain.detectors`: prose and Markdown range detectors.
- `prosidy_darn.domain.scoring`: boundary and unit punishment rules.
- `prosidy_darn.domain.segmenter`: lattice construction and dynamic
  programming.
- `prosidy_darn.domain.ir`: cue intermediate representation (IR) dataclasses.
- `prosidy_darn.application.segment`: the `SegmentText` use case.
- `prosidy_darn.application.render`: the `RenderUnits` use case.
- `prosidy_darn.application.explain`: the `ExplainSegmentation` use case.
- `prosidy_darn.ports`: protocols for driven ports.
- `prosidy_darn.adapters.inbound.cli`: Cyclopts command definitions and
  `agent-context` generation.
- `prosidy_darn.adapters.outbound.markdown`: Markdown and plain-text parser
  adapters.
- `prosidy_darn.adapters.outbound.renderers`: JSONL, SSML, WebVTT-like, and
  vendor renderers.
- `prosidy_darn.adapters.outbound.delivery`: stdout, file, webhook, and
  feedback adapters.
- `prosidy_darn.config`: composition root and Cyclopts configuration wiring.

All dependencies point inward. `prosidy_darn.domain` and
`prosidy_darn.application` must not import from `prosidy_darn.adapters`,
Cyclopts, parser packages such as `mdast`, PyO3 extension modules, HTTP
clients, filesystem delivery code, or text-to-speech (TTS) vendor libraries.

## Ports, adapters, and composition

Ports are protocols owned by the domain or application layer. Adapters
implement those protocols. Adapters must not call each other directly; an
inbound adapter calls an application use case, and the composition root wires
that use case to the outbound adapters it needs.

`prosidy_darn.config` is the composition root. It may import adapters,
Cyclopts, and concrete port implementations because its job is wiring. Domain
and application modules must stay free of those infrastructure dependencies.

## Quality gates

Run the full default gate with:

```bash
make
```

For code changes, run the relevant gates before committing:

- `make check-fmt`: verify Python and Markdown-adjacent formatting.
- `make lint`: run `yamllint` and `actionlint` over the tracked YAML and the
  workflows, then Ruff, Pylint, and blocking Skylos dead-code detection, then
  Clippy over the Rust workspace (`make lint-clippy`). The Rust workspace denies
  `missing_docs`, so every public item in the extension needs a doc comment.
- `make typecheck`: run `ty check`.
- `make test`: run the pytest suite.

For Rust extension changes, also run:

- `cargo fmt --manifest-path rust/Cargo.toml --check`: verify Rust formatting.
- `cargo check --manifest-path rust/Cargo.toml`: typecheck the Rust workspace.
- `make lint-rust`: run Clippy (as above) and the
  [Whitaker Dylint suite](https://github.com/leynos/whitaker) over the Rust
  workspace with warnings denied. The `whitaker` wrapper must be on `PATH`;
  install it with
  `cargo install --locked whitaker-installer && whitaker-installer`.

Cognitive complexity is gated by Whitaker's experimental
`macro_aware_cognitive_complexity` at `max_complexity = 9`, CodeScene's ceiling.
`rust/dylint.toml` opts in with
`[whitaker] experimental = ["macro_aware_cognitive_complexity"]`. Clippy's own
`cognitive_complexity` is not enabled, because it scores code after macro
expansion and counts branching a macro generated. Fix a finding by extracting
named helpers, never by raising the threshold.

For Markdown-only changes, run:

- `make markdownlint`: lint Markdown files and enforce Oxford spelling.
- `make nixie`: validate Mermaid diagrams.
- `git diff --check`: catch trailing whitespace and conflict markers.

### Spelling policy

Run `make spelling` to enforce this policy. It runs the pinned
`typos-config-builder gate`, which refreshes the untracked shared-dictionary
cache when its authority is newer, regenerates `typos.toml` from the shared
estate dictionary and the narrow repository policy in `typos.local.toml`, runs
its pinned Typos release over the tracked Markdown, and rejects
punctuation-sensitive shared phrase corrections such as `hand-written` in
tracked UTF-8 text. Commit the regenerated `typos.toml`; never edit it by hand.
Bump the pin by changing `TYPOS_CONFIG_BUILDER_VERSION` in the `Makefile`.

Repository exceptions belong in the local overlay as narrow exact or full-line
patterns; do not add bare accepted words for machine interfaces or formal names.

## Linting and dead-code detection

`make lint` first runs its `yamllint` and `actionlint` prerequisites (see
[YAML lint](#yaml-lint)), then these checks in order:

1. Ruff runs first with the repository's broad lint profile.
2. Pylint runs second, invoked through `uv tool run` under the managed
   `pypy@3.12` interpreter.
3. Skylos scans only `prosidy_darn` for dead code and fails the gate for every
   unexplained finding.

Run the lint gate with:

```bash
make lint
```

Ruff is the fast, comprehensive lint tier. It covers syntax hygiene, import
rules, security checks, complexity limits, docstring checks, naming,
performance warnings, pytest idioms, and Ruff-specific rules.

Pylint is the focused second tier. It is intentionally allow-listed in
`pyproject.toml`, so it catches selected diagnostics that complement Ruff
without duplicating Ruff's broader responsibility. The Pylint tier currently
focuses on logging interpolation, structural pattern matching hazards,
control-flow simplification, resource handling, deprecated standard-library
usage, mutable-iteration hazards, and selected design limits.

Skylos runs as the installed `df12-skylos` command from df12-python-lints,
pinned by `DF12_GATES_SHA` and not added to the project environment; its
`skylos` extra carries the one Skylos pin, and CI runs it through `make lint`.
`SKYLOS` uses Python 3.14 because Skylos parses source with its own runtime
abstract syntax tree (AST); the pin prevents phantom dead-code findings on
syntax older runtimes cannot parse. The production roots live in
`[tool.df12_skylos]`. Its production-only graph excludes tests (via
`[tool.skylos] exclude`) so test-only references cannot mask a dead production
symbol. The command disables uploads, provenance collection, and grep
verification; it performs no cloud or Large Language Model (LLM) analysis and
never modifies source files.

Treat every finding as dead code until a runtime caller has been verified.
Remove genuine dead code. Record a verified false positive with:

```shell
make skylos-allow SYMBOL=registered_handler \
  REASON="Loaded by the plugin registry; verified in the registry contract test"
```

`SYMBOL` avoids WSL's injected `NAME` hostname variable. `df12-skylos allow`
rejects a missing or whitespace-only symbol or reason, then records the
explanation under `[tool.skylos.whitelist.documented]`. Prefer a typed
`[tool.skylos.dead_code.entrypoints]` rule for implicit runtime callers. Use a
documented allow-list exception only when an entry-point rule cannot model that
boundary. Do not add bulk or unexplained exceptions, and remove an allow-list
entry when its dynamic boundary no longer exists. The command holds the ignored
`.pyproject.toml.df12.lock` file, so concurrent documented updates cannot
discard one another.

The lint architecture and dead-code decision are recorded in
[ADR 0008: Two-tier linting architecture](adrs/adr-0008-two-tier-linting-architecture.md)
and
[ADR 0009: Skylos dead-code detection](adrs/adr-0009-skylos-dead-code-detection.md).

## Makefile lint variables

The lint target is controlled by these Makefile variables:

- `PYLINT_PYTHON`: the interpreter used by `uv tool run` for Pylint. The
  default is `pypy@3.12`, pinned to a specific PyPy minor version so a new PyPy
  release cannot change the parsed grammar without a commit.
- `PYLINT_VERSION`: the pinned Pylint release installed by
  `uv tool run --from`. The default is `4.0.9`.
- `PYLINT_PACKAGE_TARGETS`: package paths passed to Pylint. The default is
  `prosidy_darn`.
- `PYLINT_TEST_TARGETS`: test paths passed to Pylint. The default is `tests`.
- `PYLINT_EXTRA_TARGETS`: additional Python tooling or script paths that
  should enter the PyPy-backed Pylint tier as the repository grows.
- `PYLINT_TARGETS`: the complete path list passed to Pylint. By default, this
  combines package, test, and extra targets.
- `PYLINT`: the complete `uv tool run` command that invokes Pylint under
  `PYLINT_PYTHON` at `PYLINT_VERSION`.
- `DF12_GATES_SHA`: the df12-python-lints commit that provides `df12-skylos`.
- `SKYLOS`: the installed `df12-skylos` command under Python 3.14.

Override `PYLINT_TARGETS` only for local diagnosis. Committed changes should
extend `PYLINT_PACKAGE_TARGETS`, `PYLINT_TEST_TARGETS`, or
`PYLINT_EXTRA_TARGETS` so new Python paths do not silently fall outside the
second lint tier.

## Import-boundary fitness check

The import-boundary fitness function holds the hexagonal dependency rule true:
domain, application, and ports must not import adapters, Cyclopts, Rich, the
Markdown parser package, renderer infrastructure, or delivery code. The
decision is recorded in
[ADR 0004: Import boundary fitness check](adrs/adr-0004-import-boundary-fitness-check.md).

The selected checker is `leynos/hecate`, controlled by these Makefile
variables. The stable `check-imports` seam may swap in `import-linter` if the
pinned hecate invocation is unavailable or needs replacement.

- `HECATE_REF`: the pinned full 40-character commit of the `leynos/hecate`
  repository. Update it deliberately by resolving a new head with
  `git ls-remote https://github.com/leynos/hecate.git HEAD` and reviewing the
  change.
- `HECATE_SPEC`: the `git+https` package URL assembled from the pinned
  reference.
- `HECATE`: the complete `uv tool run --python 3.14` command that invokes
  `hecate` out-of-process.

hecate is git-reference-only. Never run `uv add hecate`, `pip install hecate`,
or add it to `pyproject.toml`: the PyPI name `hecate` is an unrelated project,
so a bare-name install fetches the wrong package. Running hecate out-of-process
also keeps its Cyclopts dependency out of the project virtual environment.

The architecture-fitness check stays outside `make lint` and the
Ruff/Pylint/`ty`/Skylos quality tiers. Amended
[ADR-0008](adrs/adr-0008-two-tier-linting-architecture.md) runs Pylint under
managed PyPy 3.12, which cannot run the Python 3.14 checker. The planned gate
name is `make check-imports`; wiring it against the real package tree is
roadmap task 1.2.3. Until then the pin powers only
`tests/test_import_boundary_fitness.py`, which `make test` runs by exporting
`HECATE_REF`.

## Episodic lint policy

Prosidy Darn imports its lint policy from
[`leynos/episodic`](https://github.com/leynos/episodic). That policy keeps Ruff
as the primary lint gate and runs Pylint directly under a managed PyPy
interpreter as a second tier, while Skylos is separately provisioned for
blocking dead-code detection.

The imported policy has these local adaptations:

- `PYLINT_PACKAGE_TARGETS` and `PYLINT_TEST_TARGETS` point at `prosidy_darn`
  and `tests`, matching this repository's package and test layout.
- `PYLINT_EXTRA_TARGETS` is reserved for future Python tooling or script paths.
- Pylint remains allow-listed rather than enabling the full Pylint catalogue.
- Ruff's Python target is set to Python 3.14.
- Test files ignore selected argument-count and self-use checks that are noisy
  for pytest-style test methods.
- Skylos analyses only `prosidy_darn`, which is this repository's production
  source tree.

When `episodic` changes its lint policy, update Prosidy Darn deliberately:

1. Compare the `Makefile` lint target, `PYLINT_PYTHON`/`PYLINT_VERSION` pins,
   and Skylos pin.
2. Compare `[tool.ruff]`, `[tool.ruff.lint]`, and nested Ruff lint sections.
3. Compare `[tool.pylint.*]` sections and message allow-lists.
4. Compare `[tool.skylos.*]` rules and every documented allow-list exception.
5. Run the full local quality gates before committing.

## `pyproject.toml` lint configuration

The lint configuration lives in these `pyproject.toml` sections:

- `[tool.ruff]`: global Ruff settings, including line length, preview mode, and
  Python target version.
- `[tool.ruff.lint]`: selected Ruff rule families and project-level ignores.
- `[tool.ruff.lint.per-file-ignores]`: test-specific rule exceptions.
- `[tool.ruff.lint.flake8-import-conventions]`: banned `from` import sources.
- `[tool.ruff.lint.flake8-import-conventions.aliases]`: required import
  aliases for common libraries and standard-library modules.
- `[tool.ruff.lint.flake8-tidy-imports.banned-api]`: deprecated `typing.*`
  names that should be replaced with modern built-in, `collections.abc`,
  `contextlib`, `collections`, or `re` alternatives.
- `[tool.ruff.lint.pydocstyle]`: NumPy-style docstring convention.
- `[tool.ruff.lint.mccabe]`: cyclomatic-complexity threshold.
- `[tool.ruff.lint.pylint]`: Ruff's Pylint-compatible design thresholds.
- `[tool.pylint.main]`: recursive target expansion and maximum module length.
- `[tool.pylint.design]`: Pylint design thresholds for arguments, locals,
  statements, and positional arguments.
- `[tool.pylint."messages control"]`: the focused Pylint allow-list.
- `[tool.skylos.gate]`: strict blocking behaviour for dead-code detection.
- `[tool.skylos.whitelist]`: named false-positive exceptions, each recorded
  with a verified runtime caller under `documented`.

Keep comments in the lint sections close to the rule or threshold they explain.
This makes future imports from `episodic` easier to review and keeps policy
changes auditable.

## Testing expectations by phase

ADR-0006 scopes the test matrix by phase. Phase 1 uses `pytest` for public
import tests, developer documentation checks, and ADR link validation. Later
phases add the remaining tools when their product surfaces exist:

- `pytest-bdd` owns behavioural scenarios for command-line interface (CLI)
  workflows, renderer contracts, profile precedence, and delivery schemes.
- `syrupy` owns stable snapshots for `agent-context`, explanation output, JSONL
  cue sheets, SSML fragments, and human Rich output.
- Hypothesis or a bounded checker owns invariants over generated inputs,
  states, orderings, or transitions.

When a future adapter crosses an inference-service or model-facing boundary,
use Vidai Mock for behavioural tests. Cover deterministic success, malformed
responses, timeouts, and provider-style failure payloads before relying on a
real service.

## User-guide examples

The segmentation library and command-line interface are not implemented yet, so
`docs/users-guide.md` is a concise availability page without fenced examples.
When user-facing behaviour lands, give every example fence a stable
`tested-example` identifier. Load the examples from the published guide through
one shared loader used by integration tests and behaviour-driven scenarios, and
exercise each example in the test suite.

## Documentation update rules

Update documentation in the same change that introduces or changes a contract:

- Update [docs/users-guide.md](users-guide.md) for user-visible library,
  command-line, configuration, or output behaviour.
- Update
  [docs/prosidy-darn-technical-design.md](prosidy-darn-technical-design.md)
  when architecture, public contracts, or design rationale changes.
- Add or update an ADR when a decision constrains future implementation.
- Add component architecture documentation when internal interfaces or
  conventions outgrow this guide.

## ADR locations

Phase 1 decisions use these stable ADR locations:

- [docs/adrs/adr-0001-markdown-parser-boundary.md](adrs/adr-0001-markdown-parser-boundary.md)
- [docs/adrs/adr-0002-tokenizer-and-semantic-scoring-policy.md](adrs/adr-0002-tokenizer-and-semantic-scoring-policy.md)
- [docs/adrs/adr-0003-profile-rule-expression-policy.md](adrs/adr-0003-profile-rule-expression-policy.md)
- [docs/adrs/adr-0004-import-boundary-fitness-check.md](adrs/adr-0004-import-boundary-fitness-check.md)

Accepted scope constraints already exist:

- [docs/adrs/adr-0006-test-matrix-phase-scope.md](adrs/adr-0006-test-matrix-phase-scope.md)
- [docs/adrs/adr-0007-cli-observability-scope.md](adrs/adr-0007-cli-observability-scope.md)
- [docs/adrs/adr-0008-two-tier-linting-architecture.md](adrs/adr-0008-two-tier-linting-architecture.md)

## CodeScene coverage publication

Main owns CodeScene (CV-005). Nothing a pull request can start talks to
CodeScene or holds its credential.

- **Pull requests** (`.github/workflows/ci.yml`) run the tests, then measure
  coverage and ratchet it with the shared `generate-coverage` action over
  `./prosidy_darn`. The report is not uploaded anywhere.
- **Main** (`.github/workflows/coverage-main.yml`) is the one publisher. It
  runs on each push to `main` and on manual dispatch (which must target `main`:
  the `codescene` environment, whose deployment policy admits `main` alone,
  refuses a dispatch from any other branch before the job runs). It generates
  the same coverage, writes the ratchet baseline that pull requests compare
  against, and uploads through the shared `upload-codescene-coverage` action.
  With no `CS_ACCESS_TOKEN` in the environment, the upload step is skipped and
  a separate step writes a warning, so the run still succeeds and the publisher
  works before a CodeScene project exists.
- **Known exception.** Merges made with `GITHUB_TOKEN`, such as Dependabot
  automerge, fire no push event, so they reach the publisher only through a
  later push or a manual dispatch. A manual dispatch uploads coverage but does
  not save the ratchet baseline, which the shared action writes only on a push
  to `main`; pull requests keep comparing against the older baseline until a
  later push advances it.

The `generate-coverage` selection in both workflows must match field for field
(`python-source`, format and interpreter), and `.github/cv005.toml` repeats the
`python-source`.

### The CV-005 contract check

`make test-workflow-contracts` runs the shared `cv005-contracts` checker
against this repository's workflows. `make all` includes it, and CI runs it.
The checker is fetched from the `leynos/shared-actions` commit named by
`CV005_CONTRACTS_REF` in the `Makefile`, so the first run needs network access.
Always pin a full 40-character commit: a fix to the contract arrives as a pin
bump, never as a local copy of the rules. The command exits 0 when every clause
holds, 1 with one `clause: message` line per violation, and 2 when the tree or
the configuration cannot be read.

## YAML lint

`make lint` runs `make yamllint` and `make actionlint` as prerequisites.
`make yamllint` runs `yamllint --strict` over every tracked `.yml` and `.yaml`
file, reading `.yamllint.yml`, which extends the estate base
`.yamllint-estate.yml` (a verbatim copy of the concordat canon; do not edit
it). The base ignores Helm chart templates (`**/charts/**/templates/`), so a
tracked file there is passed to yamllint but not checked, and a local `ignore`
in `.yamllint.yml` replaces that entry rather than adding to it. Run it from
the repository root, because yamllint resolves `extends` against the current
directory. `make actionlint` checks the GitHub Actions workflows, accepting the
runner labels in `.github/actionlint.yaml`, and runs ShellCheck over their
`run:` scripts when it is on `PATH`.

Install the tools locally at the versions CI uses:
`uv tool install yamllint==1.38.0`, and the `actionlint` 1.7.12 and
`shellcheck` 0.11.0 release binaries (a package manager's builds can differ and
change what the lint reports). CI installs the same pinned versions with the
`install-yaml-lint` action of `leynos/shared-actions` before it runs
`make lint`. The `YAMLLINT` and `ACTIONLINT` variables name the commands when
they are not on `PATH`.

## Running uv through the helper

Every `uv` call in the Makefile goes through `scripts/uv_gate.py`, a copy of
the helper in
[shared-actions](https://github.com/leynos/shared-actions/tree/main/uv_gate),
with one exception, which does not use the helper: the spelling baseline
requires typos-config-builder at a release tag to be called directly. The
helper cleans the environment, uses the global uv cache, runs offline first,
and goes online at most once, only when uv proves a cache entry, a managed
Python or a Git source is missing. The copy is vendored byte for byte and is
never edited in place: the concordat `uv-gate-baseline` rule audits its digest,
so the repository's file-length and scripting-stack conventions do not apply to
it, and Ruff excludes it. `make prepare` installs the locked environment, and
every gate that runs the project depends on it. A caller's `UV=/path/to/uv` is
honoured by putting that uv's directory on `PATH`, so the executable must be
named `uv`. A Git-sourced tool that is not cached yet needs uv 0.11.28 or
newer; with an older uv, running the tool once with `uvx` warms the cache.
`uv.lock` changes only through a manual `uv lock`; the gates never change it.
||||||| 8d70eeb

## Mutation testing

`.github/workflows/mutation-testing.yml` runs mutmut daily over what changed,
and over everything when started by hand, through the shared `shared-actions`
workflow. It is informational: a surviving mutant points at a test gap and
blocks nothing.
