# Record the import-boundary enforcement decision

This ExecPlan (execution plan) is a living document. `Constraints`,
`Tolerances (exception triggers)`, `Risks`, `Progress`,
`Surprises & discoveries`, `Decision log`, `Outcomes & retrospective`,
`Conformance basis`, and `Verification plan` must remain current. Each revision
must be self-contained.

Status: APPROVED (2026-12-09) for implementation through merge by owner
instruction. `EP-M1`-`EP-M5` are complete and published; `EP-M6` records the
owner-authorized review hardening and final delivery.

Branch: `1-1-3-record-import-boundary-enforcement-decision`

Roadmap item: `1.1.3` in `docs/roadmap.md`.

Review PR: #216, opened as a draft and marked ready on 2026-12-10, targeting
`main`. PR #21 is closed and marked superseded by #216.

Current target: `origin/main` at `d57d55153f9e035a74b29ce393de22e6e02c2194`.

Rebased implementation head before this plan-closure edit:
`99b0bbe3624e5d409fba8e8c9522ab139dc45c20`.

Read `Purpose / big picture`, `Current integrated state`, `Progress`, `EP-M5`,
and `Verification plan` first. The remaining sections provide traceability,
commands, recovery, and historical evidence.

## Purpose / big picture

Roadmap 1.1.3 selects a continuous-integration (CI) fitness function for the
hexagonal dependency rule. A fitness function is an automated check that holds
an architectural property true as the system evolves. Here, source dependencies
must point inward: `prosidy_darn.domain`, `application`, and `ports` must not
import adapters, Cyclopts, parser or renderer infrastructure, delivery code, or
vendor libraries. Technical design §16 names domain and application; ADR-0004
also makes `ports` explicit.

The accepted `docs/adrs/adr-0004-import-boundary-fitness-check.md` chooses
`leynos/hecate`, source-pinned at a full commit SHA and run out-of-process with
`uv tool run --python 3.14`. Import Linter is a command-level contingency
behind the planned `make check-imports` seam, not an assumed drop-in
replacement.

The branch contains the accepted ADR, documentation contracts, and a
clean/dirty fixture demonstration.
`test_clean_tree_passes_import_boundary_check` expects exit 0, `ok is True`,
and no violations. `test_dirty_tree_fails_import_boundary_check` expects exit 1,
`ok is False`, and at least the domain-to-adapter and domain-to-external
edges. A green pytest or CI summary with skips is not fixture acceptance
evidence.

The rebase integrates those artefacts with current `main`, including canonical
ADR naming, current lint/typecheck/dead-code tooling, spelling, workflow
checks, and native-wheel validation. It does not create the real hexagonal
package layout or enable a production import gate. Those remain roadmap 1.2.1
and 1.2.3.

## Current integrated state

The original replay boundary was `28afd9fc73567c5de0369b3ce7f3af32eb1a80ff`,
and the pre-rebase head was `914c00e593c51589a6846e987d686a685cfa3707`. The ten
task-owned commits were replayed onto `d57d551` using Git's merge backend and
`zdiff3`. No rebase is active. The resulting pre-closure head is `99b0bbe`.

The integrated tree has these properties:

- One accepted ADR exists at the canonical
  `docs/adrs/adr-0004-import-boundary-fitness-check.md`. Its 2026-11-13
  filename addendum is preserved, and a 2026-12-09 integration addendum records
  current ADR-0008 runner semantics and fallback limits.
- `Makefile` retains `main`'s CV-005, mdtablefix, spelling, Skylos, Clippy, and
  workflow-contract changes. It adds only the Hecate pin/spec/command and
  test-target pin export. The command uses `$(UV)` and names ADR-0004.
- `docs/developers-guide.md` documents the Hecate pin and planned gate alongside
  the current Ruff/Pylint/`ty`/Skylos architecture. No retired Pylint shim is
  reintroduced.
- `docs/prosidy-darn-technical-design.md` §18 records ADR-0004 and removes only
  the settled import-boundary question from the open-decision list.
- `docs/contents.md` marks ADR-0004 accepted and links this ExecPlan.
- `docs/roadmap.md` marks 1.1.3 complete and records the clean/dirty evidence.
  Its durable task text deliberately omits a mutable PR number; `PR #216` is
  tracked in this plan and in GitHub.
- `tests/test_developer_docs.py` retains every `main` test and adds three
  import-boundary contracts using canonical paths and `normalize_whitespace`.
- `tests/helpers/import_boundary.py` and
  `tests/test_import_boundary_helpers.py` hold the shared pin lookup,
  availability probe, JSON/failure mapping, and their unit tests, while
  `tests/test_import_boundary_fitness.py` exercises the real checker
  out-of-process.
- No packaging manifest, lockfile, workflow, Rust source, public API, or user
  guide change was introduced by this task.

PR #20 and PR #21 are historical delivery records. PR #21 is closed with a
superseded-by-#216 comment. `PR #216` is the only current review vehicle.

`EP-M6` is the only further implementation authorized by this revision. It is
limited to the fixture diagnostic-comment and documentation corrections, helper
unit tests in the existing test module, the developer-docs contract test, the
task-owned roadmap accuracy qualification, and this ExecPlan. Production
wiring, fixture-policy hardening beyond the stated unit witnesses, fallback
activation, and dependency updates all need separate approval.

## Constraints

- Preserve the accepted Hecate decision, acceptance date, canonical ADR addenda,
  and all `main` improvements. Do not create a second ADR at the retired path.
- Do not create real `domain`, `application`, `ports`, `adapters`, or `config`
  packages. That is roadmap 1.2.1.
- Do not wire Hecate into `make lint`, `make all`, or real-source CI. Task 1.2.3
  owns that work after 1.2.1.
- Do not add Hecate to `pyproject.toml` or install the unrelated PyPI package by
  bare name. Hecate must remain an isolated full-SHA `uv tool run` invocation.
- Do not change dependency manifests, lockfiles, CI workflows, public APIs,
  document/rendering behaviour, or `docs/users-guide.md`.
- The post-rebase plan-closure commit may change only this ExecPlan. Any other
  outstanding change requires a fresh review and explicit approval.
- Use `UV_PYTHON=python3.14` for local validation. An unqualified environment
  selected Python 3.15 and triggered `main`'s intentional native-wheel guard;
  this is a validation-environment correction, not a source change.
- Keep using `zdiff3`. The operation used command-scoped Git text merging in
  place of ambient Weave selection; no global or repository merge configuration
  was changed.
- Follow `docs/documentation-style-guide.md`: Oxford en-GB spelling, 80-column
  prose, 120-column code blocks, language-tagged fences, and dash bullets.
- Force-push only after the final gates pass, and bind the lease to the recorded
  remote head `914c00e593c51589a6846e987d686a685cfa3707`.

## Tolerances (exception triggers)

The post-rebase comparison base is `99b0bbe3624e5d409fba8e8c9522ab139dc45c20`.
The ExecPlan is excluded from every size budget. Production/test Python and
executable Makefile logic are code; TOML, workflow YAML, manifests, and
lockfiles are configuration; other Markdown is documentation. Count each hunk
once.

Run these controls from the candidate root before committing. The two scoped
tracked commands and the untracked command must print nothing; porcelain status
must name only the ExecPlan:

```bash
PLAN=docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md
BASE=99b0bbe3624e5d409fba8e8c9522ab139dc45c20
git status --porcelain=v1 --untracked-files=all
git diff --name-only "$BASE" -- . ":(exclude)$PLAN"
git diff --cached --name-only "$BASE" -- . ":(exclude)$PLAN"
git ls-files --others --exclude-standard -- . ":(exclude)$PLAN"
```

After committing, `git diff-tree --no-commit-id --name-only -r HEAD` must print
only the ExecPlan.

- Files: stop if the closure commit changes any non-ExecPlan file.
- Code: zero net lines outside the historical replay and reviewed conflict
  resolutions.
- Configuration: zero net lines outside the historical replay and reviewed
  conflict resolutions.
- Documentation: zero net lines outside this ExecPlan for the closure commit.
- Interface: stop if a runtime, CLI, JSON, import, or persisted-format change is
  still required.
- Dependencies: stop if a package, pin, or lockfile change is still required.
- Architecture: stop if Hecate replacement, a different dependency rule, or a
  real-source gate appears necessary.
- Iterations: stop after three unsuccessful fixes for the same gate failure.
- Timeouts: preserve the log and conflict state. Retry with reused caches only
  after distinguishing a harness timeout from a test or compiler failure.
- Ambiguity: stop if a new conflict would change the accepted tool decision or
  task ownership rather than reconcile text and references.

The original planning allowance was 400 net documentation lines and 200
combined lines of test/fixture/Makefile code. The historical branch exceeded
the combined allowance without recording an increase. Measured against
`28afd9f`, it contained 314 net code lines, 60 net fixture-configuration lines,
and 285 net documentation lines outside the ExecPlan. This is historical
evidence, not retroactive authorization.

No comparable completed ExecPlan with repeated approved budget increases was
identified. The zero closure budgets prevent the final evidence edit from
hiding additional implementation.

`EP-M6` supersedes the closure-commit zero-scope rule for the fixture
`ty: ignore` comment, the dirty-fixture `model.py` docstring, the shared helper
module `tests/helpers/import_boundary.py` with its unit-test module
`tests/test_import_boundary_helpers.py`, the probe docstring, the
developer-docs contract test in `tests/test_developer_docs.py`, and a
task-owned accuracy qualification in the roadmap 1.1.3 entry. The roadmap,
fixture, and contract-test changes are limited to claims and contracts this
task introduced. Outside this ExecPlan, no other tracked file may change, and
no production or configuration line may change.

## Risks

- Risk: fixture tests skip and leave a green suite when the checker or pin is
  unavailable. Severity: medium. Likelihood: medium. Mitigation: collect `-rs`
  output, require both tests `PASSED`, and reject any `SKIPPED` line. Changing
  production skip behaviour is a separate task.
- Risk: external distribution and import names differ, leaving production rules
  ineffective. Severity: medium. Likelihood: medium. Mitigation: task 1.2.3
  must verify every installed import name and prove an actionable real-tree
  failure.
- Risk: the Hecate source SHA is mistaken for a locked tool environment.
  Severity: medium. Likelihood: medium. Mitigation: call it a source pin only;
  review transitive dependency constraints or locking before making a stronger
  reproducibility claim.
- Risk: Hecate's single-maintainer, off-PyPI supply chain becomes unavailable.
  Severity: medium. Likelihood: medium. Mitigation: preserve the source pin and
  Import Linter contingency. Activation needs configuration, diagnostics,
  directed-contract parity, version review, and differential fixture evidence.
- Risk: static analysis misses dynamic imports. Severity: low for this task.
  Likelihood: low. Mitigation: keep dynamic imports in composition/runtime
  infrastructure and review them explicitly.
- Risk: a timeout discards conflict work or is mistaken for a test failure.
  Severity: medium. Likelihood: observed during rebase. Mitigation: preserve
  each log, inspect process and index state, and retry with reused caches only
  when the evidence shows a harness limit rather than a code failure.
- Risk: historical `/tmp` logs disappear. Severity: low. Likelihood: high over
  time. Mitigation: put concise results in the PR execution record and label
  June results as historical rather than fresh evidence.
- Risk: recovery uses an obsolete SHA after the branch moves. Severity: high.
  Likelihood: low with controls. Mitigation: retain the named recovery refs and
  never reset or force-push again after publication without new authorization.

## Progress

- [x] (2026-06-09) Produced the initial plan after Firecrawl tooling research
  and the first six-member expert review.
- [x] (2026-06-14) Accepted ADR-0004: Hecate primary, Import Linter contingency,
  full-SHA isolated invocation, and five core groups.
- [x] (2026-06-15/16) Implemented the ADR, documentation contracts, Makefile
  pin, and fixture tests; recorded the June gates and review fixes.
- [x] (2026-12-09) Adopted the existing branch, completed Wyvern reconnaissance
  and a fresh six-expert review, and reconciled the then-stale plan status.
- [x] (2026-12-09) Passed the planning revision's formatting, Markdown, Nixie,
  whitespace, and single-file scope gates.
- [x] (2026-12-09) Published `914c00e`, closed PR #21 as superseded, and opened
  draft `PR #216` with the whole-branch review walkthrough.
- [x] (2026-12-09) Fetched `origin/main`, established the ten-commit replay
      range,
  and created recovery refs and patches before rewriting history.
- [x] (2026-12-09) Replayed all ten commits onto `d57d551`, reviewed nine
      conflict
  stops, and recorded every result in the ledger. The pre-closure head is
  `99b0bbe`.
- [x] (2026-12-09) Passed the first replayed commit's full gates: 27 tests,
  typecheck, lint/Clippy, Markdown lint, Nixie, and diff checks. Later replay
  stops passed targeted compile/format/focused-test/document/diagram gates.
- [x] (2026-12-09) Recovered from the Python 3.15 environment failure and two
  background timeout stops without changing packaging contracts or discarding
  the staged conflict resolution.
- [x] (2026-12-09) Completed target-only and range-diff audits. All target-only
  paths match after recording the intentional ADR rename, and all ten replayed
  commits are accounted for.
- [x] (2026-12-09) Passed the final full gate retry with warm caches:
  `make fmt`, `make check-fmt`, `make test`, `make typecheck`, `make lint`,
  `make markdownlint`, and `make nixie` all exited 0. `make test` reported 30
  passed, 0 failed, 0 skipped, and one snapshot passed in 725.31s. Evidence is
  under `/tmp/prosidy-darn-rebase-1-1-3-914c00e.z0JC3r/final-retry1/`.
- [x] (2026-12-09) Committed the plan closure as `51cac4c`, force-pushed with
  the recorded lease, and verified `PR #216` at that head.
- [x] (2026-12-09) Owner approved the plan for implementation through merge and
  authorized the bounded `EP-M6` review hardening.
- [x] (2026-12-09) Reproduced the hosted `lint-test` failure: CI installs `ty`
  unpinned, and 1.3.0 rejected the fixture's older `unresolved-import` ignore
  name. A bare `ty: ignore` passes both 0.0.82 and 1.3.0.
- [x] (2026-12-09) Added the CodeRabbit-requested helper unit tests and the
  real missing-config exit-2 witness. The focused file reports 20 passed, none
  skipped, with the clean, dirty, and missing-config tests `PASSED`.
- [x] (2026-12-09) First `make lint` run exposed TID251 (`typing.Iterator`) and
  PT006 (single-name `parametrize`) in the new tests. Both were fixed; the
  retried `make lint` passes with Ruff clean, Pylint 10.00/10, Skylos passed,
  and cached Clippy clean.
- [x] (2026-12-09) `make check-fmt`, `make markdownlint` (with spelling),
  `make typecheck`, `make nixie`, `make test-workflow-contracts`,
  `git diff --check`, the CI-equivalent `ty==1.3.0` check, and
  `cs delta d57d551 51cac4c` all pass. The spelling gate regenerated
  `typos.toml` byte-identically.
- [x] (2026-12-10) Completed the full `make test` retry: **48 passed, 0 failed,
  0 skipped** in 13.11 seconds. The two earlier failures were environmental:
  `test_maturin_wheel_build_summary` hit its 900-second pytest timeout while
  its isolated wheel target waited in the saturated compile-admission pool.
  Pre-warming the exact helper target through `uv run` made the build cache
  reusable, and the retry passed without changing the timeout or any test.
- [x] (2026-12-10) `make lint-rust` passed locally after an 80-minute
  compile-admission queue: Clippy was cached clean and Whitaker reported no
  findings. Hosted CI on `51cac4c` had also completed the `Run Rust lint` step
  with conclusion `success` on the unchanged Rust tree.
- [x] (2026-12-10) `cs delta` flagged new code duplication across the three
  mapping tests. They were consolidated into one parametrized test before
  publication, and the rechecked delta reports no new issue.
- [x] (2026-12-10) Published the first `EP-M6` head, cleared hosted CI
  (`lint-test`, run 48449485078, attempt 1, all steps green), and updated the
  PR description. CodeRabbit's pre-merge `Testing (Unit And Behavioural)` row
  re-ran and passed automatically.
- [x] (2026-12-10) ExecPlan assessment `PR216-EXECPLAN-20261210-01` returned
  `not yet clear` with two accuracy findings: non-string violation fields were
  coerced rather than rejected, and the probe/roadmap skip claims overclaimed
  CI coverage. Both are repaired under D17.
- [x] (2026-12-10) Follow-up assessment `PR216-EXECPLAN-20261210-02` confirmed
  both repairs and required the missing-config witness to assert the checker's
  `configuration file does not exist` diagnostic and path, plus a negative case
  for an unrelated exit-2 error; it also required the dirty-fixture docstring
  to stop claiming exclusion of the allowed edge. Both are repaired.
- [x] (2026-12-10) After the D17 repairs, the focused file reports 22 passed
  with no skips and the full suite reports 50 passed in 7.25 seconds. The other
  deterministic gates remain green on the repaired candidate; the wheel target
  was pre-warmed in the same `uv run` environment as `make test` so the 900s
  harness timeout was not repeated.
- [x] (2026-12-10) After the `-02` repairs, the focused file reports 23 passed
  and the full suite reports 51 passed in 8.30 seconds. `make check-fmt`,
  `make markdownlint`, `make lint`, `make typecheck`, `make nixie`,
  `make test-workflow-contracts`, `git diff --check`, and the CI-equivalent
  `ty==1.3.0` check are green on the candidate. Hosted CI on the prior head
  `fa07d39` also completed every step, including Whitaker, successfully.
- [x] (2026-12-10) Assessment `PR216-EXECPLAN-20261210-03` found no further
  implementation correctness defect and required only the interface-contract
  wording update for the exit-2 and malformed-output cases. It is fixed, and a
  focused confirmation is requested at the new head.
- [x] (2026-12-10) Assessment `PR216-EXECPLAN-20261210-04` cleared the whole
  plan's implementation for the assessed head with no remaining in-scope
  defect. The PR was marked ready, and the formal review then raised three
  minor findings: the obsolete publication block is now historical `EP-M5`
  evidence plus a fast-forward `EP-M6` path; the developer-docs contract uses
  stable fragments instead of full sentences; and the bare `ty: ignore` is
  retained with a version-compatibility rebuttal.
- [x] (2026-12-10) The focused suites for the formal-review fixes pass (23
  import-boundary and 16 developer-docs tests), together with `make check-fmt`,
  `make markdownlint`, `make lint`, `make typecheck`, `make nixie`,
  `make test-workflow-contracts`, `git diff --check`, and the CI-equivalent
  `ty==1.3.0` check. The full local suite again hit the known 900-second
  wheel-build queue timeout (50 passed, 1 timed out); the same test passed
  locally on the prior code head and on hosted CI, and the final head's hosted
  CI re-runs the full suite.
- [x] (2026-12-10) Assessment `PR216-EXECPLAN-20261210-05` found no further
  checker implementation defect and required the exit-code documentation
  contract to bind codes 0, 1, and 2 to their meanings, and the active `EP-M6`
  scope to name the developer-docs contract test. Both are repaired.
- [x] (2026-12-10) Assessment `PR216-EXECPLAN-20261210-06` confirmed both `-05`
  repairs and found no further implementation defect. Two remaining ExecPlan
  status/scope inconsistencies are corrected. The refreshed pre-merge checks
  then required an expanded module docstring for `tests/test_developer_docs.py`
  and a Hypothesis property test for the environment-SHA fallback invariant;
  both are added.
- [x] (2026-12-10) Hosted CI rejected the first property-test head with Pylint
  C0302 (422/400 lines). The shared helpers moved to
  `tests/helpers/import_boundary.py` and the unit tests to
  `tests/test_import_boundary_helpers.py`; every module is under 400 lines,
  `make lint` reports Pylint 10.00/10 with Skylos passed, and the focused
  suites pass 40 tests with Ruff and formatting clean.
- [x] (2026-12-10) Assessment `PR216-EXECPLAN-20261210-08` confirmed the split
  and required the SHA property to use an independent invalidity specification
  with generated near-SHA values. The test now uses a local
  length-and-character-set oracle, generates 40-character values containing a
  non-hex character, and keeps the named cases; the cache-reset comment is
  corrected.
- [ ] (2026-12-10) Publish the corrected head, clear the refreshed pre-merge
  checks, obtain the final clear assessment, and squash-merge.

## Surprises & discoveries

- Observation: `main` had moved the pending ADR to canonical ADR-0004 and
  amended ADR-0008. Impact: the accepted content now occupies the canonical
  path, retains its addendum, and uses the current Pylint-on-PyPy 3.12
  rationale rather than restoring the retired shim.
- Observation: an unqualified `uv` environment selected Python 3.15.2, while
  `main` intentionally rejects native-wheel tests on Python 3.15+. Evidence:
  `test_maturin_wheel_build_summary` and its log. Impact: local gates now use
  `UV_PYTHON=python3.14`; no source or lockfile change was made.
- Observation: the first Python 3.14 run passed both fixture tests and reached
  the wheel test before the 30-minute background harness stopped it. A later
  retry stopped during Clippy's final-crate queue wait. Evidence: preserved
  test and lint logs, no remaining processes, and an intact staged index.
  Impact: retries reused caches and completed; timeouts were not reported as
  test failures.
- Observation: the historical direct-pytest helper initially skipped when
  `HECATE_REF` was absent. Impact: the targeted runner derives the Makefile pin
  and rejects skips; the branch's later helper change adds that fallback to the
  test itself.
- Observation: current spelling and formatting gates rejected historical
  `Artifacts` and `finalises` forms. Impact: the integrated plan uses
  `Artefacts` and `finalizes`, with formatter-only reflow reviewed separately.
- Observation: clean and dirty fixture TOML files are byte-identical. CodeGraph
  import inspection confirmed clean domain-to-ports and adapter-to-domain
  edges, and dirty adapter/external violations. Impact: the positive and
  negative fixtures have concrete non-vacuity witnesses.
- Observation: CodeGraph did not expose Makefile symbols or CI YAML. Impact:
  conflict review used Git stages and complete files for those boundaries; no
  semantic claim was inferred from an unsupported lookup.
- Observation: the evidence rewrite was too large for automatic range-diff
  pairing. Impact: `9b00cc7 -> db36e83` is recorded manually and supported by a
  byte-identical reviewed-patch comparison; it is not a dropped commit.
- Historical discoveries remain valid: Hecate scans direct static imports with
  resolvable barrel expansion rather than proving transitive reachability;
  `ports` must be modelled explicitly; JSON `importer`/`imported` fields are
  more stable than prose and paths; and fixture imports must satisfy Ruff and
  `ty`.

## Decision log

- D1. Include a durable fixture demonstration in 1.1.3. Rationale: the roadmap's
  executable success criterion cannot be established by prose alone, and
  ADR-0006 scopes import-boundary checks into Phase 1. Date: 2026-06-09.
- D2. Select Hecate and document Import Linter as a command-level contingency.
  Rationale: Hecate directly models directional hexagonal groups, composition
  exceptions, barrels, JSON, and Python 3.14. Fallback activation is not a
  drop-in swap. Accepted 2026-06-14; qualified by review on 2026-12-09.
- D3. Use `uv tool run --python 3.14` at Hecate commit
  `46f8c8798e7a80a3a1ab5a13c2a000a4423ffc12`, never a project dependency or
  bare PyPI name. The SHA is a source pin, not a transitive lock. Date:
  original decision 2026-06-09; scope qualified 2026-12-09.
- D4. Model `domain`, `ports`, `application`, `adapters`, and `config` as core
  groups, with auxiliary groups for Cyclopts, Rich, Markdown parsing, and
  delivery. Rationale: omitting `ports` would misclassify legitimate inward
  edges.
- D5. Assert clean and dirty subprocess outcomes through JSON, treat exit 2 as a
  harness failure, and use a stand-in external prefix. Rationale: positive and
  negative controls avoid false greens without installing another framework.
- D6. Reserve `make check-imports` and the Hecate Makefile variables for 1.2.3;
  do not create the real gate in this task. The fixture helper does not execute
  the Makefile `HECATE` variable, so 1.2.3 must test that seam directly.
- D7. Use pytest documentation and subprocess integration tests, not Verus,
  Kani, CrossHair, Hypothesis, snapshots, or a new BDD stack. Rationale:
  ADR-0006 phase scope and no repository-owned pure kernel or generated-input
  invariant.
- D8. Preserve completed implementation rather than repeating it. Rationale: the
  accepted ADR, fixtures, roadmap closure, and review evidence already existed.
- D9. Initially deferred ADR migration and integration to an owner decision.
  Rationale: canonical naming and current tooling required an explicit choice.
- D10. Recorded the historical budget overage rather than widening the expired
  allowance. Rationale: accurate measurement is the useful recovery signal.
- D11. Initially kept the plan commit local while PR #21 was open. This was
  superseded by the owner's explicit request to publish and replace the PR.
- D12. Treat old two-tier/third-gate text as historical. Rationale: amended
  ADR-0008 changes surrounding tooling, not the inward dependency rule.
- D13. Record evidence status per invariant and retain gaps for exit 2,
  unclassified imports, fallback equivalence, and skip visibility. Rationale:
  helper inspection and historical 0/1 outcomes are not exhaustive proof.
- D14. Keep Import Linter 2.11/2.12 observations as activation context only.
  Rationale: no fallback version selection or upgrade was authorized.
- D15. Integrate using the owner-requested rebase onto `origin/main`, replace
  the old PR with draft `PR #216`, and publish with force-with-lease.
  Rationale: this preserves the accepted implementation while incorporating
  `main`'s current conventions and keeping review/recovery explicit. Date:
  2026-12-09.
- D16. Complete 1.1.3 through merge and apply the bounded `EP-M6` repairs.
  Rationale: the owner approved implementation through merge on 2026-12-09;
  hosted CI installs `ty` unpinned (1.3.0 renamed the fixture's diagnostic),
  and CodeRabbit's pre-merge check correctly identified untested helper
  branches. This supersedes the closure-commit zero-scope rule for those two
  edits only; no production, dependency, or user-facing change is authorized.
- D17. Repair the ExecPlan-assessment accuracy findings. `_violation_edges`
  now rejects non-string `importer`/`imported` fields instead of coercing them,
  and the probe docstring and roadmap 1.1.3 claim now state that tool
  unavailability remains a visible skip. The follow-up assessment also required
  the missing-config witness to assert the checker's
  `configuration file does not exist` diagnostic and path, plus a negative case
  proving an unrelated exit-2 error lacks that diagnostic; it also required the
  dirty-fixture docstring to stop claiming exclusion of the allowed edge.
  Assessment `PR216-EXECPLAN-20261210-03` found no further implementation
  defect and required only the interface-contract wording to stop describing
  the exit-2 and malformed-output cases as inspected only. Rationale:
  assessments `PR216-EXECPLAN-20261210-01` through `-03` found these in scope;
  the roadmap and fixture corrections are limited to claims this task
  introduced. Date: 2026-12-10.
- D18. Resolve the formal-review findings. The historical `EP-M5` force-push
  block is labelled as evidence and a fast-forward `EP-M6` publication path is
  documented; the developer-docs contract asserts stable identifiers and
  commitment fragments instead of full sentences; and the bare `ty: ignore` is
  retained because no named rule is accepted by both the CI-latest and locally
  installed `ty` versions, while the suppression remains line-scoped and ty's
  blanket-ignore rule is not enabled in this repository. The developer-docs
  contract test is within `EP-M6` because the owner's completion instruction
  and the assessment findings authorize repairing contracts this task
  introduced. Date: 2026-12-10.
- D19. Answer the refreshed pre-merge findings. The developer-docs module
  docstring now states its purpose, utility, and checked contracts, and a
  Hypothesis property test covers the arbitrary-string environment-SHA fallback
  invariant while the named examples remain. The shared helpers then moved to
  `tests/helpers/import_boundary.py` with unit tests in
  `tests/test_import_boundary_helpers.py`, keeping every module under the
  400-line limit and replacing test-only assertions with explicit `TypeError`
  validation. Rationale: CodeRabbit's refreshed pre-merge checks required the
  docstring and property test, and hosted CI's Pylint C0302 required the split;
  the property test matches the repository guidance for an invariant over
  arbitrary inputs. Date: 2026-12-10.
- D20. Make the SHA property independent of the implementation predicate. The
  test uses its own length-and-character-set oracle and generates near-SHA
  values instead of excluding inputs with `GIT_SHA_PATTERN`. Rationale:
  assessment `PR216-EXECPLAN-20261210-08` showed that sharing the predicate
  could hide a too-permissive regression; the named valid and invalid cases
  remain. Date: 2026-12-10.

## Outcomes & retrospective

The June implementation delivered the accepted decision, fixture proof, and
maintainer documentation. The December planning review corrected stale plan
state, made verification limits explicit, and replaced the old PR with draft
`PR #216`. The rebase then integrated the branch with current `main` without
retaining duplicate ADRs, restoring retired tooling, or changing packaging and
runtime contracts.

The accepted decision is now recorded at canonical ADR-0004. The branch
includes current formatting, spelling, Skylos, Clippy, workflow, and
native-wheel checks. The fixture's positive and negative witnesses are
explicit, and its limitations remain visible rather than being promoted to
production proof.

The process lesson is to bind each claim to a commit and a current tree. A stale
`DRAFT` status invites repeated work; a mutable PR number in the roadmap
invites drift; and an external harness timeout is not a test failure. Recovery
refs, per-stop review, and exact patch comparisons kept the rewrite auditable.

The `EP-M6` phase addressed two delivery-time findings without widening scope:
hosted CI installs `ty` unpinned and 1.3.0 renamed the fixture's diagnostic
rule, while CodeRabbit correctly identified that the harness helpers' input and
failure branches were untested. A version-independent `ty: ignore` keeps the
fixture valid across tool versions, and the new unit and missing-config
witnesses close the skip-reason and exit-2 evidence gaps. The first full lint
run then exposed two style findings in the new tests, which were corrected
before the gate turned green. The ExecPlan assessment then caught two accuracy
defects that the green gates could not: `_violation_edges` coerced non-string
fields into text, and the roadmap/probe wording implied a skip could not occur
after a successful probe. The follow-up assessment then showed that the
missing-config witness accepted the generic exit-2 mapping and that the
dirty-fixture docstring claimed more than its inclusion assertion. The witness
now asserts the checker's specific diagnostic and path, a negative case
discriminates unrelated exit-2 errors, and the fixture documentation matches
the contract. Strict validation and qualified claims keep the implementation
and its documentation within what the tests actually prove. The final merge
status and landing SHA are recorded in `Progress` and the PR execution record.

Real-tree gate wiring remains 1.2.3. Unclassified imports, skip-policy changes,
child-process deadlines, and fallback activation remain separately scoped
follow-up work, not silent completion claims.

## Context and orientation

Prosidy Darn is a Python project with a Rust extension. Domain code owns
business concepts, application code orchestrates use cases, and adapters
connect external systems through ports. `prosidy_darn.config` is the planned
composition root. The real hexagonal packages do not yet exist, so this task
demonstrates checker capability against fixtures outside the production
namespace.

Current owning artefacts are:

- `docs/adrs/adr-0004-import-boundary-fitness-check.md`: accepted policy,
  canonical and integration addenda, options, production model, and migration.
- `tests/helpers/import_boundary.py` and
  `tests/test_import_boundary_helpers.py`: shared checker command, SHA
  validation, Makefile pin fallback, availability probe, JSON/failure mapping,
  and their unit tests.
- `tests/test_import_boundary_fitness.py`: subprocess clean, dirty, and
  missing-config checker contracts.
- `tests/test_developer_docs.py`: canonical ADR inventory, users-guide guard,
  and three ADR-0004 acceptance/policy/roadmap contracts.
- `Makefile`: current target tooling plus `HECATE_REF`, `HECATE_SPEC`, `HECATE`,
  and `test: export HECATE_REF`.
- `docs/prosidy-darn-technical-design.md`: §§4, 5, 8, 9, 10, 16, and 18.
- `docs/developers-guide.md`, `docs/contents.md`, `docs/roadmap.md`, and
  `docs/repository-layout.md`: current maintainer conventions and discovery.
- `docs/complexity-antipatterns-and-refactoring-strategies.md`: the reuse and
  small-change guidance that prohibits a parallel custom import classifier.

Roadmap 1.0.1 and 1.1.1 are checked prerequisites. Roadmap 1.1.2 is checked but
is a sibling. Roadmap 1.1.4 remains open and does not block 1.2.1. The exact
successor edges are: 1.2.1 requires 1.1.3; 1.2.2 requires 1.1.1 and 1.2.1;
1.2.3 requires 1.1.3 and 1.2.1; and 1.2.4 requires 1.2.1 and 1.2.2. Tasks 1.2.2
and 1.2.3 are independent after 1.2.1.

The current helper contract is explicit. `hecate_ref()` in
`tests/helpers/import_boundary.py` accepts only a 40-character lowercase
environment SHA or reads the Makefile `?=` pin. `hecate_command()` builds an
argument vector without a shell. `run_import_boundary_check()` requests JSON
and fails on exit 2, malformed JSON, or a non-object payload. `EP-M6` adds unit
witnesses for the environment, fallback, skip, parsing, exit-2-mapping, and
non-JSON branches, plus a real missing-config exit-2 case. The 300-second
pytest marker is a harness limit, not a subprocess deadline: `run` still has no
`timeout=` or explicit child kill/reap handling. Probe caching is
process-local, and cold acquisition latency was not measured.

Focused `uv run pytest`, `make test`, and CI's Slipcover invocation are
different consumer paths. Focused pytest is not a CI reproduction. Task 1.2.3
must prove that the real `make check-imports` target drives the checker rather
than assuming that from fixture coverage.

Required reading for future work is `docs/roadmap.md`, the technical design,
`docs/developers-guide.md`, `docs/users-guide.md` (read to confirm that no
update is needed), the complexity guide, and
`docs/documentation-style-guide.md`. Read canonical ADR-0004, ADR-0006, and
amended ADR-0008 under `docs/adrs/`. Completed ExecPlans are historical
evidence, not templates to rewrite retroactively.

Relevant skills used were `execplans`, `hexagonal-architecture`,
`rust-verification`, `verus`, `codegraph-mcp`, `firecrawl-mcp`,
`logisphere-experts`, `rebase`, `sem`, and `weave-git-merge`. Wyvern agents
were read-only; Scrutineer ran documentation gates; conflict review and replay
decisions stayed with the coordinating agent.

### External tooling evidence

Initial Firecrawl research compared Hecate, Import Linter, Tach, PyTestArch, a
custom `ast` walker, and Ruff TID251. Hecate fit the directional group model;
Import Linter provided a contingency; Tach was module-graph-centred; custom
walkers duplicated maintenance; and TID251 lacked per-source direction without
brittle carve-outs. ADR-0004 retains the comparison.

On 2026-12-09, Firecrawl retrieved the README at the exact Hecate pin. It
confirmed `hecate check`, JSON selection, and exit codes 0 (clean), 1
(violations), and 2 (command, configuration, or package-root error). The README
retrieval did not independently document the test's `hecate --version` probe,
so that probe remains a consumer assumption exercised by the tests.

The pinned configuration page supplied an `ignore_imports` composition example
but did not establish unclassified-import semantics. Current Import Linter
forbidden-contract documentation confirms `source_modules`,
`forbidden_modules`, and root-level external packages with
`include_external_packages = True`. Version 2.11 research and the 2.12
release-note observation are activation context only. Oversized and obsolete
responses were discarded as evidence.

## Conformance basis

No Terms of Reference artefact was identified; none is invented. The current
upstream target is `origin/main` at `d57d551`. The rebase's historical boundary
and head were `28afd9f` and `914c00e`; the replayed head before this closure
edit was `99b0bbe`. The final head is the commit containing this revision and
is verified through `PR #216` after publication.

Governing artefacts are:

- `docs/roadmap.md` items 1.0.1, 1.1.1, 1.1.3, and 1.2.1-1.2.4.
- `docs/prosidy-darn-technical-design.md` §§4, 5, 8, 9, 10, 16, and 18.
- Canonical `docs/adrs/adr-0004-import-boundary-fitness-check.md`,
  `docs/adrs/adr-0006-test-matrix-phase-scope.md`, and amended
  `docs/adrs/adr-0008-two-tier-linting-architecture.md`.
- `docs/documentation-style-guide.md`, `docs/developers-guide.md`,
  `docs/repository-layout.md`, and `AGENTS.md` quality/file-size rules.
- The `execplans`, `hexagonal-architecture`, `rebase`, `sem`, and
  `weave-git-merge` skill contracts used for integration and review.

Traced requirements and gaps are:

- `REQ-TOOL`: select a source-pinned, CI-capable checker and documented
  contingency. Discharged by `EP-M1` and canonical ADR-0004.
- `REQ-INWARD`: prevent domain, application, and ports from importing adapter or
  framework infrastructure while allowing composition. `EP-M1` discharges the
  policy; the fixture executes domain negative controls only. Application,
  ports, composition, and production prefixes remain `GAP-REAL-TREE` for 1.2.3.
- `REQ-FIXTURE`: demonstrate allowed and forbidden outcomes. `EP-M2` and the
  replay gates supply execution; current import and identical-config evidence
  make the named witnesses non-vacuous.
- `REQ-DOCS`: align roadmap, design, guide, and index without changing user
  behaviour. Discharged by `EP-M3` and the `EP-M5` integration.
- `REQ-PHASED-VERIFICATION`: keep Phase 1 verification proportionate under
  ADR-0006. Discharged by `EP-M2` and the formal-verification decision below.
- `GAP-BASE`: reconcile canonical naming and later target tooling. Discharged by
  `EP-M5`, its conflict resolutions, target-only audit, and final gates.
- `GAP-REAL-TREE`: prove production configuration and actionable CI failure
  after 1.2.1. Deferred to 1.2.3.
- `GAP-SKIP-VISIBILITY`: fresh fixture proof must record the resolved pin and
  reject skips; `EP-M6` adds a unit witness for the computed skip reason, and
  the roadmap 1.1.3 claim now states that tool unavailability remains a visible
  skip. Discharge the fresh-evidence requirement each time evidence is
  collected.
- `GAP-EXIT2-WITNESS`: `EP-M6` executes the missing-config exit-2 path against
  the pinned checker. Malformed and non-object JSON remain unit-tested through
  a faked subprocess result, not a real CLI witness.
- `GAP-UNCLASSIFIED-IMPORTS`: only explicitly or synthetically classified
  endpoints are admitted by the model. Task 1.2.3 must probe every production
  external prefix.
- `GAP-FALLBACK-EQUIVALENCE`: Import Linter activation needs directed contracts,
  configuration/diagnostic migration, and differential clean/dirty evidence.

Trace links:

```plaintext
ROADMAP-1.0.1 -> stable canonical ADR location
  -> tests/test_developer_docs.py::test_all_adr_locations_exist
ROADMAP-1.1.3 + TDD-4/5/9/16 -> REQ-TOOL -> EP-M1
  -> tests/test_developer_docs.py::test_import_boundary_adr_is_accepted
  -> tests/test_developer_docs.py::test_import_boundary_adr_defines_hecate_decision
ROADMAP-1.1.1 + TDD-10 -> REQ-INWARD -> EP-M1
  -> ADR-0004 production allowed lists and auxiliary external groups
ROADMAP-1.1.3 -> REQ-FIXTURE -> EP-M2
  -> tests/test_import_boundary_fitness.py::test_clean_tree_passes_import_boundary_check
  -> tests/test_import_boundary_fitness.py::test_dirty_tree_fails_import_boundary_check
  -> clean import witnesses and identical clean/dirty TOML
ADR-0006 -> REQ-PHASED-VERIFICATION -> EP-M2/EP-M3
  -> focused pytest evidence and repository gates
TDD-18 + ROADMAP-1.1.3 -> REQ-DOCS -> EP-M3/EP-M5
  -> tests/test_developer_docs.py::test_import_boundary_adr_roadmap_item_is_closed
GAP-BASE -> owner-requested rebase -> EP-M5
  -> nine reviewed conflict stops + target-only audit + final full gates
GAP-REAL-TREE -> ROADMAP-1.2.3 -> future production-gate evidence
GAP-SKIP-VISIBILITY -> direct pytest -rs with both tests PASSED and pin recorded
  -> EP-M6 skip-reason unit witness
GAP-EXIT2-WITNESS -> EP-M6 missing-config behavioural test (real exit 2)
  -> EP-M6 faked-subprocess non-JSON mapping unit tests
GAP-UNCLASSIFIED-IMPORTS -> 1.2.3 external-prefix classification probes
GAP-FALLBACK-EQUIVALENCE -> future directed-contract and differential evidence
```

At each future milestone, verify that requirements and traces remain current,
the accepted dependency rule is unchanged, and no unapproved interface,
dependency, trust boundary, or persisted format appears. A falsified assumption
requires a recorded deviation and explicit approval, not silent replanning.

## Verification plan

No new production behaviour, executable helper, or formal proof artefact is
introduced by the plan-closure edit. The invariants and lemma below are proof
sketches and integration obligations, not claims of formal verification. The
original implementation used Red-Green-Refactor; missing historical transcripts
are not reconstructed.

### Abstract model

Let `M` be scanned Python modules and `X` external import prefixes. A modelled
import is an edge `(importer, imported)` in `M × (M ∪ X)` after Hecate's
statically resolvable barrel expansion. Ordered prefixes classify each admitted
endpoint into a core group (`domain`, `ports`, `application`, `adapters`,
`config`) or an auxiliary external group. Each group declares an `allowed`
relation.

`PRECONDITION-CLASSIFICATION`: every material endpoint must have a known
explicit or documented synthetic group. Current evidence does not prove that
every possible external import is classified, so unknown behaviour remains
`GAP-UNCLASSIFIED-IMPORTS`, not an implicit allow or deny. The accepted
production configuration has no `ignore_imports` exemptions. Any future
exemption set must be explicit and constrained to composition or adapter
sources.

Fixture roots and configuration must exist and be readable. Configuration
errors are neither clean results nor valid violations. Dynamic imports and
production packages are outside the fixture model until separately approved
work supplies those witnesses.

The representation relation maps JSON string fields `importer` and `imported`
to an edge, `ok` to a Boolean, and `violations` to a list of objects.
Unasserted JSON fields are outside the consumer contract. The observed process
status is `uv`'s propagated status after a successful probe; a later `uv`
failure is not independently distinguished from Hecate exit 2.

The finite observable contract is:

- clean fixture: exit 0, `ok is True`, and `violations == []`;
- dirty fixture: exit 1, `ok is False`, and both expected edges in the violation
  set;
- missing configuration: exit 2 in `EP-M6`, executed against the pinned checker
  and mapped to the harness-failure message;
- malformed or non-object JSON: intended harness failure, exercised in `EP-M6`
  through a faked subprocess result rather than a real CLI input;
- unavailable tool: existing skip behaviour, which must never be mistaken for
  execution.

### Invariants and lemmas

- `INV-DIRECTION` (policy inspected; domain cases executed): every admitted edge
  from `domain`, `application`, or `ports` must be allowed by ADR-0004. The
  dirty fixture proves domain-to-adapter and domain-external rejection only.
  Application and ports violations are deferred.
- `INV-COMPOSITION` (design inspection; execution deferred): allowing `config`
  or a relevant adapter to import infrastructure must not grant that permission
  inward. Separate allow-lists support the design, but no executable
  composition witness exists yet.
- `INV-EXIT-0-1` (executed in replay gates): clean yields `(0, true, [])`; dirty
  yields `(1, false, V)` with both expected edges in `V`. Fresh evidence
  requires `PASSED`, not skipped, tests.
- `INV-EXIT-2` (executed in `EP-M6`): a missing configuration file produces
  exit 2, and `run_import_boundary_check` fails with a message naming the
  missing path and the checker's `configuration file does not exist`
  diagnostic. An unrelated exit-2 result lacks that diagnostic, distinguishing
  the real witness from the generic mapping. Malformed and non-object JSON are
  unit-tested through a faked subprocess result and remain consumer-contract
  checks.
- `INV-HELPER-INPUTS` (executed in `EP-M6`): `hecate_ref` returns an
  environment SHA only when it is 40 lowercase hex characters, otherwise falls
  back to the Makefile pin, and returns `None` without a valid pin;
  `require_hecate` skips with the computed reason; `violation_edges` rejects
  malformed payloads, including non-string `importer` and `imported` fields.
- `INV-SHA-PROPERTY` (executed in `EP-M6`): for generated text that is not a
  40-character lowercase hexadecimal SHA, `hecate_ref` returns the Makefile
  pin. The test decides invalidity with an independent length-and-character-set
  predicate and generates near-SHA values (40 characters containing a non-hex
  character), so a too-permissive implementation pattern cannot discard the
  failing input. The named examples remain as the finite contract witnesses.
- `INV-DIAGNOSTIC-WITNESS` (executed): the dirty result names both module-dotted
  edges. Extra violations are allowed, so the claim is inclusion, not exact
  cardinality.
- `INV-INTEGRATION` (current rebase): target-only paths remain byte-identical,
  the accepted ADR occupies only its canonical path, all ten replayed commits
  are accounted for, and no conflict/rebase state remains.
- `INV-SCOPE` (closure commit): the working tree, index, untracked set, and
  commit contain no change other than this ExecPlan after the replayed
  implementation.
- `L-FIXTURE-DISCRIMINATION` (finite integration argument): the clean fixture
  contains domain-to-ports and adapter-to-domain imports, the dirty fixture
  contains both forbidden imports, and their TOML files are identical. Together
  with executed 0/1 results, these witnesses establish discrimination of the
  roadmap's named cases, not general parser or production correctness.

No additional semantic lemma is needed. No result claims Hecate internals,
transitive reachability, dynamic imports, or the real production configuration
are proved by this fixture.

### Axioms (trusted, not verified here)

- `AXIOM-HECATE`: the pinned Hecate revision implements its documented CLI,
  admitted group matching, JSON fields, and 0/1/2 exit contract. The repository
  tests the consumer boundary, not Hecate internals or arbitrary unclassified
  inputs.
- `AXIOM-UV`: `uv tool run --from git+https://...@<full-sha>` resolves pinned
  source in an isolated Python 3.14 environment and normally propagates status.
  It does not lock transitive dependencies or distinguish every later `uv`
  failure from Hecate exit 2.
- `AXIOM-PROBE`: `hecate --version` is the consumer's availability probe. Fresh
  execution, rather than the README alone, establishes that assumption.
- `AXIOM-TOML`: identical fixture TOML is interpreted using Hecate's documented
  schema. Unknown and unclassified cases remain explicit gaps.
- `AXIOM-PYTEST`: pytest reports failures and skips accurately, but a skip can
  leave a successful process exit. Evidence therefore uses `-rs`, explicit
  `PASSED` observations, and a skip-rejecting log check.
- `AXIOM-PLATFORM`: host and CI supply the interpreter, network or cache access,
  subprocess support, and compiler admission. Timeout and unavailability are
  not boundary violations.
- `AXIOM-EXTERNAL-FALLBACK`: Import Linter supports first-party source modules
  and root-level external forbidden modules when enabled. That does not
  establish the same directed relation, diagnostics, or analysis semantics as
  Hecate.

### Methods per obligation

`INV-DIRECTION` uses policy inspection and the dirty fixture. ADR-0004's
production configuration and `tests/fixtures/import_boundary/dirty/` are the
artefacts. The two domain edges are material negative controls. Application,
ports, unclassified imports, and production prefixes remain deferred.

`INV-COMPOSITION` receives design inspection only. Task 1.2.3 must add a real
composition-path consumer test before claiming production execution.

`INV-EXIT-0-1` and `INV-DIAGNOSTIC-WITNESS` use real Hecate subprocess
integration. Clean rejects false violations; dirty rejects false clean outcomes
and missing diagnostics. Fresh evidence requires the provenance-safe command
below, two `PASSED` tests, no `SKIPPED`, and the resolved pin recorded.

`INV-EXIT-2` and `INV-HELPER-INPUTS` use focused pytest witnesses added in
`EP-M6`. The missing-config test in `tests/test_import_boundary_fitness.py`
invokes the real pinned checker and asserts the harness-failure message names
the missing path and the checker's specific diagnostic, so it fails for its
intended reason. A faked unrelated exit-2 result proves that the diagnostic
assertion discriminates the real witness from the generic mapping. The
malformed-JSON, non-object, non-string-field, exit-2-mapping, and helper-input
cases in `tests/test_import_boundary_helpers.py` use a faked `run` or
monkeypatched helper-module state; they prove the consumer contract, not
Hecate's parser. The proposed BDD scenario remains unimplemented and is not
claimed as evidence.

`L-FIXTURE-DISCRIMINATION` combines executed test outcomes with current
CodeGraph import evidence and the identical-TOML Git comparison. Repeat all
three after any fixture edit.

`INV-INTEGRATION` uses recovery refs, per-stop review, exact staged/recorded
patch comparisons, target-only comparison, range diff, semantic diff, and final
full repository gates. Every automatic range-diff omission must have a manual
mapping and content evidence, as the evidence rewrite does.

`INV-SCOPE` uses working-tree, index, untracked, and commit-path controls. Any
unexpected path or state-changing gate stops delivery.

Historical Red-Green-Refactor evidence is summarized, not replayed. Red covered
missing ADR and fixture behaviour; green added the accepted ADR and passing
fixtures; review fixes were followed by focused and full gates. Exact missing
historical counts and an unabridged CI command are not invented.

### Formal verification decision

Verus is not warranted. This task adds no Rust logic, repository-owned pure
import classifier, unbounded algebraic property, or contractual business rule
requiring deductive proof. The boundary is an external CLI and fixture
configuration, where executable integration tests are the appropriate evidence.
Verus would verify a mirror rather than Hecate's parser and would add a
production bridge without additional assurance about the external tool.

Kani and CrossHair are unnecessary for this finite subprocess contract.
Hypothesis now covers the one arbitrary-input invariant: for generated text
that is not a 40-character lowercase hexadecimal SHA, `hecate_ref` falls back
to the Makefile pin. The property uses an independent invalidity predicate and
near-SHA generation, so the implementation's own pattern is not the oracle.
That is a small predicate property, not a classifier model, and does not
justify Verus, Kani, or CrossHair. A broader property suite would matter if the
repository later owned a general import classifier or generated configuration
transformation. Rust `rstest`, `googletest`, `pretty_assertions`, and `insta`
do not apply because no Rust code changes. Syrupy snapshots are unnecessary
because no output format changes; structured JSON assertions avoid path and
diagnostic churn. No `make verus` milestone is added.

### Suggested BDD features

No behavioural test or `pytest-bdd` dependency is added here. ADR-0006 defers
BDD until the applicable product surface and dependency work exist. Existing
pytest subprocess tests remain the executable evidence for the checker consumer
boundary.

If task 1.2.3 adopts BDD, the proposed feature path is
`tests/features/import_boundary_fitness.feature`, with bindings specifically in
`tests/test_import_boundary_fitness.py`. Keep it synchronized with
`INV-EXIT-0-1`, `INV-EXIT-2`, and `INV-DIAGNOSTIC-WITNESS`:

```gherkin
Feature: Import-boundary fitness
  Scenario: Reject forbidden domain imports
    Given the dirty fixture contains domain-to-adapter and domain-to-external imports
    When the selected checker runs with JSON output
    Then the checker exits 1 and "ok" is false
    And the diagnostics name both forbidden edges

  Scenario: Accept populated allowed-edge fixtures
    Given the clean fixture contains domain-to-ports and adapter-to-domain imports
    And its checker configuration is identical to the dirty fixture configuration
    When the selected checker runs with JSON output
    Then the checker exits 0 and "ok" is true
    And the violation list is empty

  Scenario: Reject an invalid checker configuration
    Given a malformed import-boundary configuration
    When the selected checker runs with JSON output
    Then the harness records exit 2 as a configuration error rather than a violation
```

These scenarios are proposed, not authorized. If adopted, bind and collect them
from `tests/test_import_boundary_fitness.py`, then run
`uv run pytest tests/test_import_boundary_fitness.py -v -rs`; expect every
scenario to pass with none skipped. An unbound feature file is not evidence.

## Plan of work

`EP-M1` through `EP-M4` are historical plateaus. Do not repeat them. `EP-M5`
records the owner-requested rebase and final validation. Production wiring
remains 1.2.3, not an implied next action.

### `EP-M1` Record and ratify the decision (historical)

Assigned `REQ-TOOL`, `REQ-INWARD`, and policy documentation. The ADR was
completed with Hecate primary, Import Linter contingency, source-SHA isolation,
five core groups, auxiliary external groups, and exit semantics. Documentation
contracts were added with the ADR changes under Red-Green-Refactor.

Acceptance evidence `E1`: `uv run pytest tests/test_developer_docs.py -v`
reports the ADR acceptance and policy tests passing. Historical June result:
passed; the integrated replay repeats the focused contract checks.

Conformance check: the decision agrees with design §§4, 5, 9, and 16; no
runtime interface or project dependency is added.

Recovery: new contradictory evidence requires an ADR addendum or new plan, not
rewriting the accepted rationale silently.

Remaining gap: production-tree correctness is deferred to 1.2.3.

Compatibility decision: none.

### `EP-M2` Prove clean and dirty fixture behaviour (historical)

Assigned `REQ-FIXTURE` and `REQ-PHASED-VERIFICATION`. The implementation added
the Makefile source pin, clean/dirty fixture trees and TOML, and subprocess
tests. Later fixes added direct-pytest/CI pin derivation and environment-SHA
validation.

Acceptance evidence `E2`: the focused provenance-safe command reports both tests
`PASSED`, none skipped, and the resolved source pin. Historical June tests
passed; rebase replay gates execute the same tests. The current read-only
import and TOML checks provide non-vacuity evidence.

Conformance check: no real package or real-source gate is created. Exit 2 is an
inspected harness-failure branch, not an executed case.

Recovery: tool unavailability must remain a visible skip and is not fresh
proof. Never bypass the fixture with a bare package install.

Remaining gaps: production configuration, dynamic imports, exact violation
cardinality, and stricter skip/pin-validation policy.

Compatibility decision: none; tests and tool variables are internal.

### `EP-M3` Align documentation and close the task (historical)

Assigned `REQ-DOCS`. The design, developers' guide, contents index, and roadmap
were aligned, and the original implementation gates and CodeRabbit reviews were
recorded before PR delivery.

Acceptance evidence `E3`: June implementation records show `make check-fmt`,
`make markdownlint`, `make nixie`, `make typecheck`, `make lint`, and
`make test` passing. `make fmt` also passed. These are historical results;
`EP-M5` collects fresh integrated evidence.

Conformance check: roadmap 1.1.3 is checked, 1.2.x remains open, and the users'
guide needs no update.

Recovery: missing historical logs are a limitation, not a failure to hide.
Collect fresh evidence when an approved change requires it.

Remaining gap at that plateau: integration with the evolving base. `EP-M5`
discharges it.

Compatibility decision: none.

### `EP-M4` Reconcile the plan and replace the review vehicle (historical)

The planning revision completed Wyvern reconnaissance and a six-expert review,
added conformance and verification contracts, and corrected stale plan status.
It then published `914c00e`, closed PR #21 as superseded, and opened draft
`PR #216` with the whole-branch walkthrough and current limitations.

Acceptance evidence `E4`: the planning commit contained only the ExecPlan;
formatting, Markdown, Nixie, whitespace, and scope checks passed. `PR #216` was
verified as draft with the expected head, branch-linked plan, session
reference, and validation section.

Conformance check: no repeated implementation or duplicate PR was presented as
approved. The old PR received a superseded-by-#216 comment.

Recovery: local recovery material and the original remote head were preserved
before the later rebase.

Remaining gap at that plateau: rebase onto current `main`, addressed by `EP-M5`.

Compatibility decision: none.

### `EP-M5` Rebase and validate the integrated branch (current)

Assigned `GAP-BASE`, `REQ-DOCS`, `INV-INTEGRATION`, and final fresh evidence for
`REQ-FIXTURE`. Fetch the PR target, establish the ten-commit range, and
preserve recovery refs/patches. Replay on a detached candidate with `zdiff3`
and the command-scoped Git text driver. Stop for each conflict and review stop.

Nine conflicts were resolved by explicit review. The Makefile retained all
target improvements and added Hecate only. Canonical ADR content, guide,
design, roadmap, contents, tests, and plan were reconciled without duplicate
decision sources. Formatting and spelling corrections were kept separate from
semantic intent in the operation receipt.

Acceptance evidence `E5`:

- the ledger contains all ten replayed commits;
- the recorded patches match the reviewed staged resolutions;
- target-only paths are byte-identical after the explicit ADR rename mapping;
- range diff and the manual evidence-rewrite mapping account for every commit;
- `make check-fmt`, `make test`, `make typecheck`, and `make lint` pass on the
  final integrated tree, with Markdown lint, Nixie, and `git diff --check`;
- the plan-closure commit contains only this ExecPlan;
- force-with-lease publishes the final head and the PR records the new evidence.

Conformance check: canonical ADR-0004 is accepted, current target improvements
remain, no new interface/dependency/trust boundary appears, and all deferred
gaps remain linked. Any new semantic deviation would block publication.

Recovery: use the named recovery refs and operation receipt before publication.
After publication, make corrections with new commits rather than another reset
or unapproved force-push.

Remaining gaps: real-tree wiring and the explicitly listed verification
hardening/fallback work. No compatibility machinery is needed.

### `EP-M6` Complete review hardening and deliver (current)

Assigned `REQ-FIXTURE`, `GAP-SKIP-VISIBILITY`, `GAP-EXIT2-WITNESS`, and final
delivery. The owner approved this bounded phase on 2026-12-09.

- Replace the fixture's version-specific `ty: ignore[unresolved-import]` with a
  version-independent `ty: ignore`. Hosted CI installs `ty` unpinned; 1.3.0
  renamed the diagnostic to `import-not-found`, while 0.0.82 rejects that name
  and uses `unresolved-import`. The bare form is the only spelling accepted by
  both. ty's `blanket-ignore-comment` rule is default-`ignore`, and this
  repository enables no ty rule configuration.
- Add shared helper functions in `tests/helpers/import_boundary.py` and unit
  tests in `tests/test_import_boundary_helpers.py` for `hecate_ref` environment
  precedence, invalid-value fallback, and missing-pin `None`; a
  `require_hecate` skip-reason witness; `violation_edges` parsing and
  malformed-payload rejection; and `run_import_boundary_check` exit-2 and
  non-JSON mapping. The split keeps every file under the 400-line limit.
- Add a behavioural missing-config test that exercises the pinned checker's real
  exit-2 path instead of only inspecting the branch.
- Correct the PR description's test-coverage claims and record the new
  evidence.
- Rerun every applicable repository gate, publish, clear hosted CI and the
  CodeRabbit pre-merge row, complete the ExecPlan assessment, mark the PR
  ready, and squash-merge when authorized.

Acceptance evidence `E6`:

- `UV_PYTHON=python3.14 make typecheck` and the unpinned-CI-equivalent
  `ty==1.3.0` check both pass on the integrated tree;
- the focused fixture run reports every test `PASSED`, including the real
  missing-config exit-2 witness, with no `SKIPPED` line when the checker is
  available;
- `make check-fmt`, `make test`, `make typecheck`, `make lint`,
  `make lint-rust`, `make markdownlint`, `make spelling`, `make nixie`,
  `make test-workflow-contracts`, and `git diff --check` pass;
- CodeScene's local delta reports no new issue, or its absence is reported as a
  limitation rather than a pass;
- hosted `lint-test` is green for the final head and the pre-merge row has a
  CodeRabbit-confirmed disposition;
- the ExecPlan completeness assessment is clear for the approved revision, and
  the proof assessment is recorded `not applicable`;
- the PR is ready and squash-merged at the accepted head, with the landing SHA
  verified.

Conformance check: the changes are test, fixture, contract-test, and
documentation corrections; no runtime, dependency, workflow, public API, or
user-facing behaviour changes.

Recovery: an unexpected gate or review finding stops the phase and is recorded;
do not widen scope into 1.2.x work without new approval.

## Milestones and plateaus

`EP-M1` through `EP-M4` are coherent historical states. `EP-M5` is coherent
only when the final commit is reviewed, every required gate passes, and the
branch is published with the recorded lease. The original branch remains
recoverable through named refs until that acceptance point. `EP-M6` is coherent
only when its two repairs pass all gates, hosted CI and the pre-merge row are
clear, the ExecPlan assessment is clear for the approved revision, and the PR
is ready or merged.

No milestone adds compatibility aliases, duplicate ADRs, facade modules,
parallel classifiers, migration wrappers, or temporary gates. The pre-1.0
internal tool and test surfaces require no compatibility layer. The ADR
migration updated affected consumers together and retained the canonical
addendum.

## Concrete steps

Run final validation from the candidate root in one fail-fast sequence. Keep
the Python target explicit, and use separate logs with preserved pipeline
statuses. `make fmt` is mutating and must run before the checking gates.

```bash
set -euo pipefail
export UV_PYTHON=python3.14
LOG_ROOT=/tmp/prosidy-darn-pr216-ledger/gates
mkdir -p "$LOG_ROOT"
make fmt 2>&1 | tee "$LOG_ROOT/fmt.log"
make check-fmt 2>&1 | tee "$LOG_ROOT/check-fmt.log"
make markdownlint 2>&1 | tee "$LOG_ROOT/markdownlint.log"
make spelling 2>&1 | tee "$LOG_ROOT/spelling.log"
make lint 2>&1 | tee "$LOG_ROOT/lint.log"
make lint-rust 2>&1 | tee "$LOG_ROOT/lint-rust.log"
make typecheck 2>&1 | tee "$LOG_ROOT/typecheck.log"
make test 2>&1 | tee "$LOG_ROOT/test.log"
make nixie 2>&1 | tee "$LOG_ROOT/nixie.log"
make test-workflow-contracts 2>&1 | tee "$LOG_ROOT/workflow-contracts.log"
git diff --check 2>&1 | tee "$LOG_ROOT/diff-check.log"
```

Expected result: every command exits 0, all tests pass without fixture skips,
Markdown lint and spelling report no violations, Nixie validates all diagrams,
and `git diff --check` prints nothing. If a command fails, stop and inspect its
log. Do not treat a background timeout as a repository failure without reading
that evidence.

For focused fixture provenance after the integrated tree is built, run:

```bash
set -euo pipefail
export UV_PYTHON=python3.14
LOG=/tmp/prosidy-darn-pr216-ledger/gates/fixture-pytest.log
grep -nE '^HECATE_REF\s*\?=' Makefile
env -u HECATE_REF UV_CACHE_DIR=.uv-cache UV_TOOL_DIR=.uv-tools \
  uv run pytest tests/test_import_boundary_fitness.py \
  tests/test_import_boundary_helpers.py -v -rs 2>&1 | tee "$LOG"
grep -F 'test_clean_tree_passes_import_boundary_check PASSED' "$LOG"
grep -F 'test_dirty_tree_fails_import_boundary_check PASSED' "$LOG"
grep -F 'test_missing_config_is_reported_as_a_configuration_error PASSED' "$LOG"
grep -F 'test_unrelated_exit_2_failure_lacks_the_missing_config_diagnostic PASSED' "$LOG"
if grep -F 'SKIPPED' "$LOG"; then
  printf '%s\n' 'fixture evidence contains a skip' >&2
  exit 1
fi
```

Expected result: the Makefile source pin is printed, the clean, dirty, and
missing-config tests are `PASSED`, and no skip is present. This direct-pytest
diagnostic is not a CI reproduction.

Run the CI-equivalent unpinned `ty` and the local CodeScene delta separately,
because the repository target uses the installed `ty`:

```bash
set -euo pipefail
export UV_PYTHON=python3.14
env UV_CACHE_DIR=.uv-cache UV_TOOL_DIR=.uv-tools \
  uv tool run --python 3.14 --from 'ty==1.3.0' ty check \
  2>&1 | tee /tmp/prosidy-darn-pr216-ledger/gates/ty-1.3.0.log
cs delta d57d551 HEAD 2>&1 | tee /tmp/prosidy-darn-pr216-ledger/gates/cs-delta.log
```

Expected result: `ty==1.3.0` reports no diagnostic, and `cs delta` reports no
new issue for the candidate. If `cs` cannot reach its licence service, record
the delta as unverified rather than clean.

Final integration audit:

```bash
OLD_BASE=28afd9fc73567c5de0369b3ce7f3af32eb1a80ff
OLD_HEAD=914c00e593c51589a6846e987d686a685cfa3707
TARGET=d57d55153f9e035a74b29ce393de22e6e02c2194
git diff --check "$TARGET" HEAD
git range-diff "$OLD_BASE..$OLD_HEAD" "$TARGET..HEAD"
git status --porcelain=v1 --untracked-files=all
```

Review every range-diff omission or unpaired commit. The known evidence rewrite
is manually mapped `9b00cc7 -> db36e83`; later plan commits should be listed
explicitly. Do not accept an empty review just because Git exits 0.

The force-push block below is historical `EP-M5` evidence: it binds the lease
to pre-rebase head `914c00e`, which has already been replaced. It documents how
the rebase was published and must not be rerun.

```bash
BRANCH=1-1-3-record-import-boundary-enforcement-decision
EXPECTED_REMOTE=914c00e593c51589a6846e987d686a685cfa3707  # historical EP-M5
git push --force-with-lease="refs/heads/$BRANCH:$EXPECTED_REMOTE" \
  git@github.com:leynos/prosidy-darn.git \
  HEAD:"refs/heads/$BRANCH"
git fetch git@github.com:leynos/prosidy-darn.git \
  "+refs/heads/$BRANCH:refs/remotes/origin/$BRANCH"
git ls-remote git@github.com:leynos/prosidy-darn.git \
  "refs/heads/$BRANCH"
```

For `EP-M6` and later corrections after publication, push normally and verify
the fast-forward result; stop if the remote head is not an ancestor of the
validated local head:

```bash
BRANCH=1-1-3-record-import-boundary-enforcement-decision
git push git@github.com:leynos/prosidy-darn.git HEAD:"refs/heads/$BRANCH"
git fetch git@github.com:leynos/prosidy-darn.git \
  "+refs/heads/$BRANCH:refs/remotes/origin/$BRANCH"
git ls-remote git@github.com:leynos/prosidy-darn.git \
  "refs/heads/$BRANCH"
```

Expected result: the remote head equals the validated local `HEAD` and the
tracking ref matches. Do not force-push again after publication; add a
corrective commit instead.

## Validation and acceptance

The original task is accepted because the canonical ADR is accepted, its policy
contracts exist, the clean/dirty demonstrations have passing evidence, and
roadmap 1.1.3 is checked on the branch.

The rebase revision is accepted only when:

- the replayed and post-rebase commits account for every original task commit
  and the final plan update;
- all reviewed conflict decisions preserve the accepted Hecate decision and
  current `main` improvements;
- one accepted ADR exists at the canonical path, with no retired-path duplicate;
- target-only paths are unchanged except for explicitly reviewed branch-owned
  paths;
- `make check-fmt`, `make test`, `make typecheck`, and `make lint` pass on the
  final tree, with Markdown lint, Nixie, and diff checks;
- focused fixture evidence records the source pin and two `PASSED` tests with no
  skips;
- the closure commit contains only this ExecPlan;
- the worktree is clean, no rebase state remains, and the remote head matches
  the validated local head after the historical `EP-M5` force-with-lease and the
  `EP-M6` fast-forward corrections;
- `PR #216` is open and ready for review once readiness is verified, and its
  summary, walkthrough, validation evidence, notes, and links describe the
  integrated branch rather than the superseded pre-rebase state.

No performance, new security-scan, snapshot, Rust-behaviour, or formal-proof
criterion is added. Future code milestones must restore all applicable unit,
behavioural, property, integration, and end-to-end requirements.

## Idempotence and recovery

Read-only Git and semantic inspection are safe to repeat. Gates may create
ignored caches but must not change tracked state. If formatting changes an
unrelated file, stop and restore it; never broaden the commit.

The pre-rebase recovery refs are:

```plaintext
refs/recovery/1-1-3/20261209T090927Z/old-base
refs/recovery/1-1-3/20261209T090927Z/old-head
refs/recovery/1-1-3/20261209T090927Z/target
```

They resolve to `28afd9f`, `914c00e`, and `d57d551` respectively. The operation
receipt and native recovery patch are under
`/tmp/prosidy-darn-rebase-1-1-3-914c00e.z0JC3r/`. The patch was verified to
start with `diff --git`, and the pre-operation staged, unstaged, and untracked
manifests were empty.

Before publication, an aborted or rejected candidate may be restored from those
refs only after proving that no unrelated or manual-resolution work would be
lost. Use the recorded target for any retry; do not silently follow a moved
remote. Keep conflict stages and patches before any abort or reset.

After publication, do not reset or force-push again to repair content. Add a
focused corrective commit and rerun the applicable gates. If the lease fails,
inspect the actual remote head and stop for direction rather than weakening the
lease.

## Artefacts and notes

Historical Hecate source pin:

```plaintext
46f8c8798e7a80a3a1ab5a13c2a000a4423ffc12
```

Historical one-shot dirty-fixture evidence:

```plaintext
fixture_pkg.fixture_domain.adapter_breach -> fixture_pkg.fixture_adapters.runtime
fixture_pkg.fixture_domain.external_breach -> pretend_framework
exit=1
```

Current fixture non-vacuity evidence:

```plaintext
clean fixture_domain/model.py -> fixture_ports.protocols
clean fixture_adapters/runtime.py -> fixture_domain.model
dirty fixture_domain/adapter_breach.py -> fixture_adapters.runtime
dirty fixture_domain/external_breach.py -> pretend_framework
clean hecate.toml identical to dirty hecate.toml (git diff --no-index exit 0)
```

Historical implementation measurements from `28afd9f..914c00e`:

```plaintext
27 files changed, 1940 insertions(+), 980 deletions(-)
```

The pre-rebase plan-only commit `914c00e` changed one file with 1232 insertions
and 1044 deletions. Earlier implementation categories measured against
`28afd9f` before that plan edit were 314 net code lines, 60 net configuration
lines, and 285 net documentation lines outside the ExecPlan.

Rebase identities and replay map:

```plaintext
OLD_BASE  28afd9fc73567c5de0369b3ce7f3af32eb1a80ff
OLD_HEAD  914c00e593c51589a6846e987d686a685cfa3707
TARGET    d57d55153f9e035a74b29ce393de22e6e02c2194

2ad826e -> 7e5c5508f1d330ff42793a2b76bcb99553913a19
0dbd9a1 -> b3bd3aee31318d3b7e53726967d227f05553358a
9b00cc7 -> db36e83db3b0a7d6e6b1658d8cd5e765944dafd5
c96096f -> e3c4e09be2542fe93ed9a11125bdf551af81edce
d96e2a7 -> 6da8e45626aae0efd9dbee184caa55822ee7d73a
afed99e -> 60d07b660e9cebfc991153989d0d0128428f6dbe
473724e -> a17fe03b224c605b0e2dae84b4d018d5f8be3dbe
1311a2b -> 2b6e5f0eb71091dd22ec28e01f645f298a55be53
12f1674 -> eaf0b652c0328ea66ab5cc4fc3957295af664085
914c00e -> 99b0bbe3624e5d409fba8e8c9522ab139dc45c20
```

The evidence rewrite is manually mapped and patch-verified; the follow-up
commit was amended only for reviewed formatting. The final plan-closure commit
follows `99b0bbe` and is identified through the final Git and PR evidence.

Current delivery observations:

```plaintext
`PR #216`: OPEN, ready for review (marked ready 2026-12-10), targets main
PR #21: CLOSED, superseded by #216
PR #15: MERGED historical planning PR
PR #20: historical implementation PR
target-only audit after ADR rename mapping: 54 paths, no differences
```

Gate evidence is under `/tmp/prosidy-darn-rebase-1-1-3-914c00e.z0JC3r/gates/`
and its `final/` subdirectory. The first replayed commit's full gate recorded
27 passing tests, typecheck, lint/Clippy, Markdown lint, Nixie, and diff
checks. Later replay stops used targeted checks. The final `final-retry1/` run
passed all seven gates: 30 tests passed with no failures or skips and one
snapshot passed in 725.31s; typecheck, lint/Clippy, Markdown/spelling, Nixie,
formatting, and scope checks passed. The final head and remote verification are
recorded in the PR execution record after publication.

External references:

- [Pinned Hecate README](https://raw.githubusercontent.com/leynos/hecate/46f8c8798e7a80a3a1ab5a13c2a000a4423ffc12/README.md):
  CLI and exit-code contract.
- [Import Linter forbidden contracts](https://import-linter.readthedocs.io/en/stable/contract_types/forbidden/):
  source, forbidden, and external-package semantics.
- [Import Linter release notes](https://import-linter.readthedocs.io/en/stable/release_notes/):
  activation context only; no dependency change is authorized.

The original research also used Hecate configuration documentation, PyPI name
metadata, Tach documentation, Ruff TID251 documentation, and _Building
Evolutionary Architectures_. ADR-0004 remains the authoritative decision record.

## Interfaces and dependencies

This task adds no runtime interface, Python module, Rust API, dependency,
workflow, or persisted format. `docs/users-guide.md` is unchanged because users
observe no behaviour change.

The internal checker contract is derived from canonical ADR-0004 and the
fixture test assertions; it is not a new interface:

```plaintext
command: hecate check --config <path> --format json
configuration: [tool.hecate] has include_external_packages and ignore_imports;
               each group has name, prefixes and allowed
JSON: object with ok: boolean, violations: list[object]
violation: importer and imported are module-dotted strings
clean fixture: exit 0, ok = true, violations = []
dirty fixture: exit 1, ok = false, violations includes both expected edges
missing config: exit 2, executed against the pinned checker; the failure names
                the path and `configuration file does not exist`, while an
                unrelated exit-2 result lacks that diagnostic
malformed or non-object JSON: intended harness failure, unit-tested with a
                              faked subprocess result
```

Only those fields and cases are normative here. The production policy has no
`ignore_imports` exemptions. Other JSON metadata, transitive analysis, dynamic
imports, and arbitrary input behaviour remain outside the contract.

The reuse policy reserves the future `make check-imports` name and existing
Hecate variables rather than adding a custom AST walker or parallel policy.
Task 1.2.3 creates the target and must exercise it directly, rather than only
the fixture helper's separately constructed command.

The planned Import Linter contingency is not capability-equivalent or drop-in.
Activation requires as many `forbidden` contracts as needed to reproduce this
relation:

- `domain` forbids `application`, `adapters`, `config`, and classified external
  infrastructure;
- `ports` forbids `application`, `adapters`, `config`, and classified external
  infrastructure;
- `application` forbids `adapters`, `config`, and classified external
  infrastructure;
- external packages are root-level names with
  `include_external_packages = True`.

Activation also requires configuration and diagnostic migration, reviewed
version selection, and differential clean/dirty evidence. Hecate-specific JSON
assertions cannot be reused unchanged. Historical 2.11 research and current
2.12 observations are context only, not locked requirements or upgrade
instructions.

## Revision note

- 2026-06-09: initial draft captured repository findings, Firecrawl research,
  the first expert review, approval gate, test-first milestones, validation,
  and PR requirements.
- 2026-06-09: corrected interpreter framing for Python 3.14 and distinguished
  tool isolation from the managed PyPy lint tier.
- 2026-06-15/16: implementation added the accepted ADR, fixtures, gates, review
  fixes, roadmap closure, push, and PR delivery.
- 2026-12-09: planning reconciliation corrected stale status, added conformance,
  proof sketches, non-vacuity controls, recovery, and expert-review revisions.
  Publication replaced PR #21 with draft `PR #216`.
- 2026-12-09: rebased all ten task commits onto `origin/main` at `d57d551`.
  Integrated canonical ADR-0004, current ADR-0008 semantics, current quality
  and packaging gates, and replacement `PR #216`. Recorded nine conflict
  resolutions, timeout recovery, replay mapping, target-only audit, and the
  remaining verification gaps. Final full-gate and publication evidence is
  collected in `Progress` and the PR execution record.
- 2026-12-09: owner approved completion through merge. `EP-M6` records the
  version-independent fixture `ty` ignore, CodeRabbit-requested helper unit
  tests, the real missing-config exit-2 witness, the refreshed PR description,
  and final delivery.
- 2026-12-10: published the `EP-M6` head, cleared hosted CI and the pre-merge
  row, then repaired the two ExecPlan-assessment findings: strict string-only
  violation fields and qualified probe/roadmap skip claims.
- 2026-12-10: follow-up assessment `-02` confirmed the first repairs and led to
  a specific missing-config diagnostic assertion with its negative control and
  a dirty-fixture docstring correction.
- 2026-12-10: assessment `-03` found no further implementation defect and led
  only to the interface-contract wording correction for the now-executed exit-2
  and malformed-output cases.
- 2026-12-10: assessment `-04` cleared the implementation; the formal review
  then led to the historical publication-block labelling, stable-fragment
  documentation contracts, and the version-compatibility rebuttal for the
  line-scoped `ty` suppression.
- 2026-12-10: assessment `-05` confirmed no further checker defect and led to
  binding each documented exit code to its meaning and reconciling the active
  `EP-M6` scope with the developer-docs contract test.
- 2026-12-10: assessment `-06` confirmed the `-05` repairs; refreshed pre-merge
  checks then led to the expanded developer-docs module docstring and the
  Hypothesis environment-SHA property test.
- 2026-12-10: split the shared checker helpers and unit tests out of the
  422-line fitness module, satisfying Pylint C0302 and the repository's
  400-line limit.
- 2026-12-10: assessment `-08` confirmed the split and led to an independent
  SHA-invalidity predicate with near-SHA generation in the property test.
