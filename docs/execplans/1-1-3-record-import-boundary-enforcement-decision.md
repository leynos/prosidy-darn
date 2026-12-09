# Record the import-boundary enforcement decision

This ExecPlan (execution plan) is a living document. The sections `Constraints`,
`Tolerances (exception triggers)`, `Risks`, `Progress`,
`Surprises & discoveries`, `Decision log`, `Outcomes & retrospective`,
`Conformance basis`, and `Verification plan` must remain current. Each revision
must remain self-contained.

Status: COMPLETE (implementation and planning reconciliation complete on the
task branch; integration, publication and further changes need owner approval)

Branch: `1-1-3-record-import-boundary-enforcement-decision`

Roadmap item: `1.1.3` in `docs/roadmap.md`.

Request context: on 2026-12-09 the owner requested a planning-only update for
roadmap 1.1.3 on the existing branch. The request names
`docs/adrs/adr-0004-import-boundary-fitness-check.md`; the branch instead
contains the already accepted `docs/adr-004-import-boundary-fitness-check.md`.
"Adopted branch" and "task branch" both mean the branch named above.

Planning revision: 2026-12-09. This revision records and reviews existing work;
it does not authorize another implementation. Read `Purpose / big picture`,
`Current state and owner gates`, `Outcomes & retrospective`, `EP-M4`, and
`Verification plan` first. The remaining sections supply constraints, trace
links, commands, and historical evidence.

## Purpose / big picture

Roadmap item 1.1.3 selects the continuous-integration (CI) fitness function
that prevents `prosidy_darn.domain` and `prosidy_darn.application` from
importing adapters, Cyclopts, parser packages, renderer infrastructure, or
delivery code. A fitness function is an automated check that preserves an
architectural characteristic as the system evolves. Here the characteristic is
the hexagonal dependency rule: source dependencies point inward, and the
composition root is the exception that wires concrete adapters to ports.
Technical design §16 names domain and application; the accepted architectural
decision record (ADR) also makes `prosidy_darn.ports` an inward core group.

The adopted branch already satisfies the roadmap 1.1.3 outcome. The accepted
`docs/adr-004-import-boundary-fitness-check.md` chooses `leynos/hecate`, source
pinned by a full commit SHA and run out-of-process through `uv tool run`, with
`import-linter` documented as a command-level fallback behind the future
`make check-imports` seam. `tests/test_import_boundary_fitness.py` records
clean and dirty fixture outcomes. Documentation-contract tests, the roadmap,
technical design, developers' guide, and contents index were aligned by the
branch implementation; the narrower guide wording does not erase ADR-004's
explicit `ports` policy.

A maintainer can observe fresh evidence by reading the accepted ADR and running
`uv run pytest tests/test_import_boundary_fitness.py -v -rs`. Both fixture
tests must be `PASSED`, not `SKIPPED`. The clean fixture must produce exit 0,
`"ok": true`, and no violations. The dirty fixture must produce exit 1,
`"ok": false`, and at least the two expected forbidden edges; additional
violations are permitted. A green CI or pytest summary with skips is not
fixture acceptance evidence. These are existing artefacts, not instructions to
recreate them.

This 2026-12-09 planning pass changes only this ExecPlan. It reconciles the
stale `DRAFT` header and future-tense milestones with the completed branch,
records divergence from current `origin/main`, and defines an approval gate for
any integration or hardening. It deliberately does not reopen the accepted tool
selection.

## Current state and owner gates

The adopted branch and its remote tracking ref were at commit `12f1674` when
this revision began. Current `origin/main` was `d57d551`; the merge base is
`28afd9f`. No rebase, merge, cherry-pick, force-push, or shared-history rewrite
was performed.

The two revisions differ materially:

- On this branch, roadmap 1.1.3 is checked, ADR-004 is accepted at
  `docs/adr-004-import-boundary-fitness-check.md`, and the fixture and
  documentation tests exist.
- On `origin/main`, roadmap 1.1.3 remains unchecked and the pending ADR is
  `docs/adrs/adr-0004-import-boundary-fitness-check.md`. A 2026-11-13 addendum
  makes that four-digit `docs/adrs/` path canonical without changing the
  pending decision. Base ADR-0006 has a corresponding canonical path and
  2026-11-12 addendum; integration must retarget references to it as well.
- The base contains later ADR-008 amendments. Its Python quality architecture
  includes Ruff, Pylint on PyPy 3.12, `ty`, and Skylos; the branch's references
  to a two-tier lint architecture, a "third gate", and `pylint-pypy-shim` are
  historical branch context, not current-base guidance.
- Planning pull request (PR) #15 is merged. Implementation PR #21 is open and
  non-draft on this branch. A push to the adopted branch changes PR #21's diff.
  This planning pass must not push, repurpose PR #21 as a planning-only PR, or
  open a duplicate PR for the same head and base without explicit owner
  direction. A local planning commit is permitted; publication is not.

The owner alone must decide whether and how to integrate the existing branch,
whether PR #21 should remain the implementation vehicle, and whether any
verification hardening is worth a new task. If integration is approved, the
candidate end state is one accepted ADR at the owner-selected canonical path,
no duplicate ADR, preserved clean/dirty evidence, current ADR-006/ADR-008
references, and roadmap 1.1.3 checked on the integrated branch only while its
integrated gates pass. Those edits require a separately approved plan.

The principal integration options are:

| Option                                                        | Review scope                                                     | History                                                                     | Duplicate-ADR risk                                                     | PR effect                                        | Required evidence                                                    |
| ------------------------------------------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------ | -------------------------------------------------------------------- |
| A. Rebase or merge `main` into this branch, then canonicalize | Existing implementation plus conflict reconciliation             | Rebase rewrites the branch and needs explicit approval; merge adds a commit | Low if the pending base ADR receives the accepted content              | PR #21 continues                                 | Full integrated gates and canonical-link checks                      |
| B. Transplant the work to a fresh branch from `main`          | New focused implementation diff and retirement of the old branch | No rewrite of the old branch                                                | Low if only canonical ADR-0004 remains                                 | Supersede or close PR #21 and open a replacement | Full integrated gates and explicit PR disposition                    |
| C. Merge as-is and canonicalize afterwards                    | Initial review is smaller but follow-up is broader               | No pre-merge rewrite                                                        | High during the transition; may leave two ADRs or a non-canonical path | PR #21 continues                                 | Both merge and follow-up gates; not recommended                      |
| D. Defer integration and park the branch                      | This plan only                                                   | None                                                                        | None introduced                                                        | PR #21 remains unchanged                         | Record the pending base state; recommended default for this revision |

_Table 1: Owner-gated integration options; none is authorized by this revision._

For publication, the exact owner approval phrase is
`Publish commit <SHA> to PR #21`, using the local planning commit supplied in
the execution record. Expected result: that one plan-only commit is pushed to
the existing implementation PR; no new draft PR is created. For integration
planning, use `Prepare an integration plan for 1.1.3 using option <A/B/C>`.
Expected result: a new plan and approval gate, not immediate code changes. For
verification hardening, use `Prepare a fixture-hardening plan for 1.1.3`;
expected result: separately scoped proof of skip, timeout, fallback, and
real-tree behaviour.

Silence, the checked roadmap item, and historical implementation approval are
not approval for new work. No human-only merge or rebase command is prescribed
by this planning revision.

## Constraints

- Edit only
  `docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md` in this
  planning pass. Do not edit code, fixtures, configuration, ADRs, guides, the
  roadmap, the Makefile, workflows, or dependency manifests.
- Leave roadmap 1.1.3 checked on this branch. Do not mark it done on another
  branch merely because this implementation exists here. Leave all 1.2.x items
  (1.2.1 through 1.2.4) unchanged.
- Do not repeat the accepted implementation, create another fixture family, or
  reopen the Hecate decision without new evidence and explicit approval.
- Do not create both `docs/adr-004-...` and `docs/adrs/adr-0004-...`. The branch
  uses the former; current `main` canonically uses the latter. Reconciling them
  is an integration decision, not a planning-edit side effect.
- Do not create the real `prosidy_darn.domain`, `application`, `ports`,
  `adapters`, or `config` packages. That is roadmap task 1.2.1.
- Cyclopts, Rich, `pytest-bdd`, syrupy, and Hypothesis belong to 1.2.2. Hecate
  is never a project dependency in any task: invoke it only through the pinned
  `uv tool run --from git+...@<sha>` specification in D3. Do not change any
  dependency manifest in this revision.
- Do not wire the checker into `make lint`, `make all`, or a real-source CI
  gate. Task 1.2.3 owns that work after 1.2.1 creates the package layout.
- Keep Hecate out of the project virtual environment. The accepted invocation
  is `uv tool run --python 3.14 --from` with a full 40-character git commit
  SHA; never import Hecate in-process or install the unrelated PyPI package
  named `hecate` by bare name.
- Preserve public APIs, user-facing behaviour, document/rendering boundaries,
  transformation fixtures, source layout, escaping, and diagnostics. This task
  changes none of them. `docs/users-guide.md` therefore needs no update.
- Preserve accepted ADR history. Any later move to ADR-0004 must retain the
  canonical-rename addendum and update every path and identifier reference in
  one approved integration change. That inventory includes canonical ADR-0006,
  amended ADR-0008, tests, roadmap, design §18, guide, contents, this ExecPlan,
  and the base style guide's ADR-naming rule. Replace the accepted ADR's stale
  `pylint-pypy-shim`/two-tier precedent with the then-current ADR-008 rationale
  rather than carrying it forward mechanically.
- Follow `docs/documentation-style-guide.md`: British English with Oxford
  spelling, 80-column prose and bullets, 120-column code blocks, dash bullets,
  language-tagged fences, and captions for tables.
- Implementation begins only after explicit user approval. The historical
  approval recorded below applied to the original implementation, not to this
  planning revision or future integration.

## Tolerances (exception triggers)

The comparison base for this planning revision is adopted commit `12f1674`. The
ExecPlan file is excluded from every file-count and line-size budget, whether
counted in the working tree or in a commit. Classify production and test
Python, fixture Python, and executable Makefile logic as code; TOML, workflow
YAML, manifests, and lockfiles as configuration; and other Markdown as
documentation. Assign each changed hunk to one category.

Run the following scope controls from the repository root before committing.
The tracked working-tree and index diff commands must print nothing, the
untracked command must print nothing, and porcelain status must name only this
ExecPlan. This covers tracked, staged, and untracked files.

```bash
git status --porcelain=v1 --untracked-files=all
git diff --name-only 12f1674 -- . \
  ':(exclude)docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md'
git diff --numstat 12f1674 -- . \
  ':(exclude)docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md'
git diff --cached --name-only 12f1674 -- . \
  ':(exclude)docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md'
git diff --cached --numstat 12f1674 -- . \
  ':(exclude)docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md'
git ls-files --others --exclude-standard -- . \
  ':(exclude)docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md'
```

After committing, `git diff-tree --no-commit-id --name-only -r HEAD` must print
only `docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md`. For
category measurements after commit, use `git diff --numstat 12f1674..HEAD` with
the same exclusion. Additions minus deletions are net lines; additions plus
deletions are churn. The limits below measure net lines independently by
category.

- Files: stop if any non-ExecPlan file changes. The permitted count is zero.
- Code: stop above zero net lines. No code change is authorized.
- Configuration: stop above zero net lines. No configuration change is
  authorized.
- Documentation: stop above zero net lines outside the ExecPlan. No guide,
  roadmap, design, or ADR edit is authorized.
- Interface: stop if a runtime API, CLI, JSON schema, persisted format, or
  public import change appears necessary.
- Dependencies: stop if any dependency addition, removal, upgrade, or pin
  change appears necessary.
- Architecture: stop if work would replace Hecate, alter the dependency rule,
  move the ADR, or wire a real-source gate.
- Iterations: stop if a planning gate remains red after three focused fixes.
- Time: stop and report if the planning revision exceeds two hours of active
  work; do not expand scope to finish quickly.
- Ambiguity: stop if integration choices would produce materially different
  ADR paths, PR scope, or verified behaviour without owner direction.

The original plan allowed 400 net documentation lines and 200 combined net
lines of tests, fixtures, and Makefile changes. It did not record a budget
increase. Measured against `28afd9f`, the completed branch contains 314 net
code lines in 19 files, 60 net configuration lines in two fixture TOML files,
and 285 net documentation lines in five files, excluding this ExecPlan. The old
combined 200-line allowance was therefore exceeded; this is historical
evidence, not retroactive authorization. The zero budgets above prevent this
planning-only revision from normalizing that overage.

No comparable completed ExecPlan with an approved repeated budget increase was
identified. The closest plans,
`1-0-1-baseline-developer-docs-and-initial-adr-files.md` and
`1-1-1-markdown-parser-boundary-adr.md`, informed the documentation and test
categories but did not justify another implementation allowance.

## Risks

- Risk: a stale `DRAFT` header or future-tense steps cause re-implementation.
  Severity: high. Likelihood: medium. Mitigation: the status, historical
  milestones, and zero non-ExecPlan budgets state that the branch work is done.
- Risk: integration mixes the branch's ADR-004 path with the canonical base
  ADR-0004 path. Severity: high. Likelihood: high without reconciliation.
  Mitigation: require one canonical file, retain its rename addendum, update
  references atomically, and obtain owner approval before integration.
- Risk: the branch is reviewed as though it already equals `main`. Severity:
  high. Likelihood: medium. Mitigation: name both revisions and the merge base;
  do not claim merge, current-base gate success, or roadmap closure on `main`.
- Risk: fixture tests skip and the pytest suite remains green when `uv`, a
  valid pin, or a working Hecate probe is unavailable. Severity: medium.
  Likelihood: medium. Mitigation: acceptance evidence must show both tests
  `PASSED`, not `SKIPPED`, using `-rs`; any stricter no-skip policy or pin
  validation change requires a separate approved task.
- Risk: clean-fixture imports could disappear during a future edit, making its
  pass result vacuous. Severity: medium. Likelihood: low. Mitigation: CodeGraph
  confirmed the current domain-to-ports and adapter-to-domain witnesses, and a
  Git comparison found the clean and dirty TOML files identical. Preserve those
  witnesses and compare both configurations during any future edit.
- Risk: external distribution names differ from top-level import names, leaving
  a production rule ineffective. Severity: medium. Likelihood: medium.
  Mitigation: task 1.2.3 must verify installed import names against the real
  dependency set and prove an actionable real-tree failure.
- Risk: Hecate's single-maintainer, off-PyPI supply chain becomes unavailable.
  Severity: medium. Likelihood: medium. Mitigation: retain the full-SHA source
  pin and the documented `import-linter` command-level fallback behind the
  planned `make check-imports` name. Activation requires configuration,
  diagnostic, semantic-parity, and version review; it is not a drop-in swap.
- Risk: the source SHA does not lock the tool's transitive environment.
  Severity: medium. Likelihood: medium. Mitigation: describe the existing pin
  as source reproducibility only. A future tool-update or 1.2.3 plan must
  review transitive dependency constraints or locking before claiming an
  environment is reproducible.
- Risk: the availability probe omits the resolved spec, and its cached failure
  remains sticky for one pytest process. Severity: low. Likelihood: medium.
  Mitigation: report the pin separately in fresh evidence and retry in a new
  process. Richer probe diagnostics, child deadlines, and cache policy are
  owner-gated hardening, not edits authorized here.
- Risk: static analysis misses dynamic imports. Severity: low for this task.
  Likelihood: low. Mitigation: preserve the accepted convention that dynamic
  imports live in composition or runtime infrastructure and receive review.
- Risk: historical `/tmp` logs disappear. Severity: low. Likelihood: high over
  time. Mitigation: distinguish recorded historical evidence from current
  observations and collect new logs for this planning revision without claiming
  that they reproduce the June implementation runs.

## Progress

- [x] (2026-06-09) Produced the initial plan after tooling research and a
  six-member community-of-experts review.
- [x] (2026-06-14) Recorded ADR-004 as accepted: Hecate primary,
  `import-linter` fallback, isolated full-SHA invocation, and five core groups.
- [x] (2026-06-15) Received historical approval and implemented the ADR,
  documentation contracts, Makefile pin, and clean/dirty fixture tests.
- [x] (2026-06-15) Recorded clean exit 0 and dirty exit 1 evidence, including
  both forbidden edges, then passed formatting, Markdown, diagram, typecheck,
  lint, and test gates.
- [x] (2026-06-16) Opened the implementation PR, expanded roadmap evidence,
  fixed direct-pytest/CI pin discovery, addressed review findings, and recorded
  passing follow-up gates and zero-finding CodeRabbit reviews.
- [x] (2026-12-09 01:08Z) Confirmed task 1.1.3, adopted the existing branch,
  and set tracking to
  `origin/1-1-3-record-import-boundary-enforcement-decision`.
- [x] (2026-12-09 01:22Z) Verified base divergence, PR #15 merged and PR #21
  open/non-draft, and measured the historical category budgets.
- [x] (2026-12-09) Loaded `hexagonal-architecture`, `rust-verification`,
  `verus`, `codegraph-mcp`, `execplans`, `logisphere-experts`, and
  `firecrawl-mcp`; used a three-member Wyvern team for read-only planning
  reconnaissance.
- [x] (2026-12-09) Rechecked pinned Hecate exit codes and Import Linter's
  forbidden-contract external-package semantics with Firecrawl.
- [x] (2026-12-09) Completed a fresh six-member community-of-experts review and
  applied its blocker and concern revisions to this plan.
- [x] (2026-12-09) Passed sequential `make fmt`, `make check-fmt`,
  `make markdownlint`, and `make nixie` through Scrutineer, followed by direct
  `git diff --check` and working-tree/index/untracked scope controls. The
  formatter changed only this ExecPlan. Scrutineer's sandbox could not run Git
  operations in this worktree, so the parent completed those checks directly.
- Delivery rule: keep the planning commit local while PR #21 is open. Do not
  push or change either PR without the exact owner approvals in
  `Current state and owner gates`; record the local commit SHA in the execution
  record.
- Future owner gate, not part of `EP-M4` completion: obtain explicit direction
  before integration, publication, or further implementation.

## Surprises & discoveries

- Observation: the branch plan said `DRAFT` while its progress and outcomes
  recorded completion. Evidence: this file before the 2026-12-09 revision.
  Impact: the status now describes completion on the task branch only.
- Observation: the requested ADR path matches current `main`, not the adopted
  branch. Evidence: branch `docs/adr-004-...` and base `docs/adrs/adr-0004-...`
  with the latter's 2026-11-13 canonical-filename addendum. Impact: integration
  must move content and references deliberately; this pass creates neither file.
- Observation: base ADR-008 has substantive August and September amendments.
  Evidence: the read-only `origin/main` comparison identified Skylos and plain
  Pylint on PyPy 3.12. Impact: old two-tier/third-gate wording is historical;
  integration must re-read the current ADR rather than resolve text
  mechanically.
- Observation: clean and dirty fixtures use separate `CLEAN_CONFIG` and
  `DIRTY_CONFIG` paths. Evidence: `tests/test_import_boundary_fitness.py`.
  Impact: old wording claiming one shared config path was imprecise and is not
  used as a verification assumption here.
- Observation: `_require_hecate` can skip both tests after unavailable-tool or
  failed-probe outcomes, and `_hecate_ref` can fall back after a malformed
  environment override. Evidence: `_hecate_ref`, `_hecate_unavailable_reason`,
  and `_require_hecate`. Impact: passing pytest output alone is insufficient;
  acceptance evidence must show that neither Hecate test skipped.
- Observation: the dirty test requires the two expected edges but permits
  additional violations. Evidence:
  `expected_edges - _violation_edges(payload)`. Impact: the test establishes
  presence, not exact diagnostic cardinality.
- Observation: initial CodeGraph fixture results were empty, but explicit
  `codegraph_index_files` calls exposed the imports. Evidence:
  `clean/fixture_pkg/fixture_domain/model.py` imports
  `fixture_pkg.fixture_ports.protocols`;
  `clean/fixture_pkg/fixture_adapters/runtime.py` imports
  `fixture_pkg.fixture_domain.model`; the dirty modules import the adapter and
  `pretend_framework`. `git diff --no-index --quiet` returned 0 for the clean
  and dirty `hecate.toml` files. Impact: positive and negative witnesses and
  identical rule configuration are current observations, not assumed history.
- Observation: CodeGraph still exposes no Makefile symbols or CI YAML. Evidence:
  failed Makefile symbol lookup and the unsupported file classes. Impact:
  current claims about those files rely on historical plan or Git evidence and
  are labelled as such; no unsupported fresh validation claim is made.
- Observation: the original combined code/fixture/Makefile budget was exceeded
  without a recorded increase. Evidence: `git diff --numstat 28afd9f..HEAD`
  classified by the rules in `Tolerances`. Impact: this planning pass uses zero
  non-ExecPlan budgets; future work needs evidence-based budgets.
- Observation: PR #21 is now non-draft although the historical plan called it
  draft. Evidence: authenticated `gh pr list` on 2026-12-09. Impact: the plan
  records current state and does not update that PR as though it were a new
  planning PR.
- Historical discoveries remain relevant: Hecate parses direct static imports
  and expands resolvable barrels rather than proving transitive reachability;
  `ports` must be modelled explicitly; JSON `importer` and `imported` fields
  are more stable than prose or absolute paths; CI's direct pytest path
  motivated Makefile pin fallback; and fixture imports must also satisfy Ruff
  and `ty`.

## Decision log

- D1. Decision: include a durable fixture demonstration in 1.1.3. Rationale:
  the roadmap's executable success criterion cannot be established by prose
  alone, and ADR-006 scopes import-boundary checks into Phase 1. Date/Author:
  2026-06-09 / original planning agent.
- D2. Decision: select `leynos/hecate` as primary and document `import-linter`
  as a command-level fallback. Rationale: Hecate directly models directional
  hexagonal groups, composition exceptions, barrel expansion, JSON, and Python
  3.14; the fallback preserves a PyPI-based contingency. Activation is not a
  drop-in swap and requires configuration, diagnostics, and semantic-parity
  work. Date/Author: 2026-06-09 / original planning agent; accepted in ADR-004
  on 2026-06-14; qualified by expert review on 2026-12-09.
- D3. Decision: invoke Hecate out-of-process through `uv tool run --python 3.14`
  at full commit `46f8c8798e7a80a3a1ab5a13c2a000a4423ffc12`, never through a
  project dependency or bare PyPI name. Rationale: source reproducibility, the
  PyPI name collision, and keeping the checker's Cyclopts dependency out of the
  project environment. The source SHA is not a transitive-dependency lock.
  Date/Author: original decision 2026-06-09; pin resolved 2026-06-15; scope
  qualified 2026-12-09.
- D4. Decision: model `domain`, `ports`, `application`, `adapters`, and `config`
  as core groups, with auxiliary groups for Cyclopts, Rich, Markdown parsing,
  and delivery. Rationale: an omitted `ports` group would misclassify
  legitimate inward imports, while external groups express infrastructure
  prohibitions by their absence from inward `allowed` lists. Date/Author:
  2026-06-09 / original planning agent.
- D5. Decision: assert clean and dirty subprocess outcomes through JSON fields,
  treat exit 2 as harness failure, and use a stand-in external import.
  Rationale: this provides positive and negative controls without installing an
  unnecessary framework or coupling tests to prose and paths. Date/Author:
  2026-06-09 / original planning agent.
- D6. Decision: reserve `make check-imports` and `HECATE_REF`/`HECATE_SPEC`/
  `HECATE` as the future seam, but defer its creation and real-tree wiring to
  1.2.3. Rationale: tool contingency planning does not require doing the later
  task prematurely, and the current fixture helper does not exercise the
  Makefile `HECATE` command. Date/Author: 2026-06-09 / original planning agent;
  scope clarified 2026-12-09.
- D7. Decision: use pytest documentation and subprocess integration tests, not
  Verus, Kani, CrossHair, Hypothesis, snapshots, or a new BDD stack in 1.1.3.
  Rationale: ADR-006's phase scope and the absence of a repository-owned pure
  kernel, generated input invariant, output format, or user workflow make those
  methods disproportionate. Date/Author: 2026-06-09; reaffirmed 2026-12-09.
- D8. Decision: mark the plan complete on this branch and prohibit another
  implementation under this revision. Rationale: the accepted ADR, tests,
  roadmap closure, and review evidence already exist. Date/Author: 2026-12-09 /
  planning reconciliation.
- D9. Decision: do not choose or perform the ADR migration during planning.
  Rationale: the canonical base path differs and touches identifiers and many
  references; the owner must approve an integration approach. Date/Author:
  2026-12-09 / planning reconciliation.
- D10. Decision: record the historical budget overage and permit zero
  non-ExecPlan changes in this revision. Rationale: accurate measurement is
  more useful than retroactively widening an expired tolerance. Date/Author:
  2026-12-09 / planning reconciliation.
- D11. Decision: keep the planning commit local and leave PR #15 and PR #21
  unchanged; do not push or open a duplicate planning PR without explicit owner
  approval. Rationale: #15 is merged and #21 is an open non-draft
  implementation PR for the same branch, so pushing would change #21. The safe
  default preserves review scope and rollback. Date/Author: 2026-12-09 /
  planning reconciliation after Doggylump, Wafflecat and Dinolump review.
- D12. Decision: preserve the original tool-isolation rationale but treat the
  branch's two-tier-lint description as historical. Rationale: base ADR-008
  amendments change surrounding quality tooling, not the inward dependency
  rule. Date/Author: 2026-12-09 / planning reconciliation.
- D13. Decision: record evidence status per invariant and add explicit gaps for
  untested exit 2, unclassified imports, fallback equivalence, and skip
  visibility. Rationale: the six-expert panel found that helper inspection and
  historical 0/1 outcomes must not be described as exhaustive execution.
  Current clean import witnesses and identical fixture TOML files resolve the
  positive-control blocker without new tests. Date/Author: 2026-12-09 / full
  community-of-experts review.
- D14. Decision: retain current Import Linter documentation and its 2.12
  release-note entry only as deferred activation context. Rationale: the
  accepted ADR and historical 2.11 research remain unchanged; no fallback
  version selection or upgrade is authorized. Date/Author: 2026-12-09 /
  planning reconciliation after Wafflecat review.

## Outcomes & retrospective

The original implementation completed on 2026-06-15 and received follow-up
fixes on 2026-06-16. It delivered the accepted Hecate decision, documented the
command-level fallback, added a source pin, production-policy example,
documentation contracts, clean and dirty fixture demonstrations, roadmap
closure, and aligned maintainer docs. Historical local gates passed, and
recorded CodeRabbit reviews ended with zero findings. The implementation branch
was pushed and PR #21 was opened.

The completed branch is not evidence that current `main` contains the decision
or passes its gates. The branch diverges from `d57d551`; PR #21 remains open
and non-draft; canonical ADR naming and surrounding lint architecture have
advanced on the base. Real-tree gate wiring remains task 1.2.3.

The main process lesson is to reconcile plan status and measurements at each
milestone. A fully checked progress log under a `DRAFT` header invites repeated
work, and an unrecorded budget overage hides estimation error. This revision
corrects the record without changing accepted technical decisions or claiming
fresh implementation evidence.

This plan's `COMPLETE` status covers only the existing task-branch outcome and
this planning reconciliation. Any integration, publication, skip-policy
hardening, tool update, or production gate work must receive its own approval
and updated conformance and verification links.

## Context and orientation

Prosidy Darn is a Python project with a Rust extension boundary. Hexagonal
architecture keeps business concepts and port protocols independent of CLI,
parser, renderer, delivery, filesystem, network, and vendor adapters. The
application layer orchestrates use cases through ports; `prosidy_darn.config`
is the planned composition root that may connect concrete implementations.

At the branch's scaffold stage, the real hexagonal packages do not exist.
Consequently 1.1.3 proves tool capability against isolated fixture trees rather
than claiming production-tree correctness. The fixture trees live under
`tests/fixtures/import_boundary/clean/` and `dirty/`, outside the real package
namespace.

The principal current-branch artefacts are:

- `docs/adr-004-import-boundary-fitness-check.md`: accepted decision, options,
  production policy, migration path, risks, and architectural rationale.
- `tests/test_import_boundary_fitness.py`: subprocess fixture integration tests
  and their pin/probe/exit-code helpers.
- `tests/test_developer_docs.py`: ADR acceptance, required-policy phrases,
  roadmap closure, ADR discoverability, and documented gate contracts.
- `Makefile`: historical `HECATE_REF`, `HECATE_SPEC`, and `HECATE` definitions
  and test-target pin export. CodeGraph cannot parse this file, so the literal
  current text was not re-read during this planning reconnaissance.
- `docs/prosidy-darn-technical-design.md`: §§4, 5, 8, 9, 10, 16, and 18 define
  the inward rule, ports, configuration boundary, package API, parser boundary,
  fitness requirement, and decision closure.
- `docs/developers-guide.md`: package layout, quality gates, tool pin, fallback
  seam, and phase-scoped testing conventions.
- `docs/roadmap.md`: prerequisites and the boundary between 1.1.3 and 1.2.x.
- `docs/contents.md` and `docs/repository-layout.md`: documentation discovery
  and ownership.
- `docs/complexity-antipatterns-and-refactoring-strategies.md`: guidance to keep
  future integration small and avoid parallel classifier implementations.

Roadmap 1.0.1 and 1.1.1 are checked prerequisites. Roadmap 1.1.2 is checked but
is a sibling, not a prerequisite. Roadmap 1.1.4 remains open and does not block
1.2.1. The exact successor edges are: 1.2.1 requires 1.1.3; 1.2.2 requires
1.1.1 and 1.2.1; 1.2.3 requires 1.1.3 and 1.2.1; and 1.2.4 requires 1.2.1 and
1.2.2. After 1.2.1, tasks 1.2.2 and 1.2.3 are independent. Task 1.2.3, not this
plan, owns the production-config correctness proof.

The existing Hecate helper contract is explicit. `_hecate_ref()` accepts a
40-character lowercase environment SHA or reads the Makefile's `?=` pin.
`_hecate_command()` builds an argument vector without a shell.
`_run_import_boundary_check()` requests JSON and fails on exit 2, malformed
JSON, or a non-object payload. `test_clean_tree_passes_import_boundary_check`
asserts exit 0, `ok is True`, and no violations.
`test_dirty_tree_fails_import_boundary_check` asserts exit 1, `ok is False`,
and the presence of both expected importer/imported pairs. The module's
300-second `pytest.mark.timeout` is a pytest harness limit, not a bounded
subprocess deadline: `_run` has no `timeout=` or explicit child kill/reap
handling. The process-local availability cache does not coordinate separate
pytest workers, and cold acquisition latency was not measured. These resource
limits are residual hardening gaps, not acceptance claims.

Focused `uv run pytest`, the `make test` aggregate, and CI's recorded Slipcover
pytest invocation are three different consumer paths. The focused command below
is diagnostic evidence, not a CI reproduction. `_hecate_command()` builds its
own source spec from `HECATE_REF`; it does not execute the Makefile `HECATE`
variable. Task 1.2.3 must prove that its real `make check-imports` target
drives the intended checker instead of inferring that from fixture coverage.

For novice readers: a barrel is an `__init__.py` re-export; Ruff TID251 is a
global banned-import rule; `ty` is the Python type checker; Skylos is the
blocking dead-code scanner; and Makefile `?=` assigns a default that an
existing environment value may override.

Required reading for any future integration is `docs/roadmap.md`, the technical
design, `docs/developers-guide.md`, `docs/users-guide.md` (read to confirm that
no update is needed),
`docs/complexity-antipatterns-and-refactoring-strategies.md`, and the
documentation style guide. Read branch
`docs/adr-006-test-matrix-phase-scope.md` and
`docs/adr-008-two-tier-linting-architecture.md`; read base
`docs/adrs/adr-0004-import-boundary-fitness-check.md`,
`docs/adrs/adr-0006-test-matrix-phase-scope.md`, and
`docs/adrs/adr-0008-two-tier-linting-architecture.md`, including the latter's
"Addendum — 2026-08-23: Skylos fourth Python quality tier" and "Amendment
(2026-09-25): plain Pylint on PyPy 3.12". Read completed ExecPlans as history;
do not rewrite them to match later code.

Relevant skills are `execplans` for this approval gate and living sections,
`hexagonal-architecture` for dependency direction and ports, `codegraph-mcp`
for indexed repository navigation, `rust-verification` and `verus` for
proportionate proof selection, `firecrawl-mcp` for external tool contracts, and
`logisphere-experts` for multi-perspective design review. The planning team
used CodeGraph and a context pack for repository evidence; no Wyvern agent ran
repository gates or edited files.

### External tooling evidence

Initial Firecrawl research compared Hecate, Import Linter, Tach, PyTestArch, a
custom `ast` walker, and Ruff TID251. Hecate fit the directional group model;
Import Linter provided the fallback; Tach was module-graph-centred; custom
walkers duplicated maintenance; and TID251 lacked per-source direction without
brittle carve-outs. The ADR retains the full comparison.

On 2026-12-09, Firecrawl retrieved the README at the exact Hecate pin. It
confirmed `hecate check`, JSON format selection, and exit codes 0 (clean), 1
(violations), and 2 (command, configuration, or package-root error). The README
retrieval did not independently document the test's `hecate --version`
availability probe, so that probe remains a consumer-side assumption requiring
fresh execution. The pinned configuration page supplied a concrete
`ignore_imports` composition example but did not substantiate broader matching
or unclassified-import semantics.

Current Import Linter documentation and its 2.12 release-note entry are
deferred activation context under D14, not a version choice or upgrade
instruction. Its forbidden-contract page confirms `source_modules`,
`forbidden_modules`, and root-level external packages with
`include_external_packages = True`. An oversized general GitHub scrape and an
obsolete Import Linter URL were discarded and are not evidence.

## Conformance basis

No Terms of Reference artefact was identified; none is invented. Except where
explicitly labelled as base comparison, repository documents were inspected at
task-branch `12f1674`. Current-base comparisons refer to `origin/main` at
`d57d551`. The common ancestor is `28afd9f`.

The governing artefacts are:

- `docs/roadmap.md` items 1.0.1, 1.1.1, 1.1.3, and 1.2.1-1.2.4.
- `docs/prosidy-darn-technical-design.md` §§4, 5, 8, 9, 10, 16, and 18.
- Branch `docs/adr-004-import-boundary-fitness-check.md`,
  `docs/adr-006-test-matrix-phase-scope.md`, and
  `docs/adr-008-two-tier-linting-architecture.md`; base
  `docs/adrs/adr-0004-import-boundary-fitness-check.md`,
  `docs/adrs/adr-0006-test-matrix-phase-scope.md`, and amended
  `docs/adrs/adr-0008-two-tier-linting-architecture.md`.
- `docs/documentation-style-guide.md`, `docs/developers-guide.md`,
  `docs/repository-layout.md`, and the repository `AGENTS.md` quality and
  400-line code-file rules. Integration must reconcile the base style guide's
  `docs/adrs/adr-nnnn-title-slug.md` convention, not only the ADR file itself.
- The `execplans`, `hexagonal-architecture`, `rust-verification`, and `verus`
  skill contracts used for this revision.

The traced requirements and remaining gaps are:

- `REQ-TOOL`: select a source-pinned, CI-capable import checker and a documented
  contingency. Discharged by `EP-M1` and ADR-004; full environment and semantic
  parity are not claimed.
- `REQ-INWARD`: prevent domain, application, and ports from importing adapter or
  framework infrastructure while allowing composition. `EP-M1` discharges the
  policy; the dirty fixture executes only domain-to-adapter and domain-external
  negative controls. Application, ports, composition, and production prefixes
  remain inspection/deferred evidence under `GAP-REAL-TREE` in 1.2.3.
- `REQ-FIXTURE`: demonstrate that the selected check passes allowed edges and
  fails deliberate violations. `EP-M2` supplies historical 0/1 execution;
  current CodeGraph evidence confirms clean domain-to-ports and
  adapter-to-domain imports, and Git confirms identical clean/dirty TOML. This
  is finite fixture evidence, not production completeness.
- `REQ-DOCS`: align the roadmap, technical design, maintainer guide, and index
  without changing user behaviour. Discharged on this branch by `EP-M3`.
- `REQ-PHASED-VERIFICATION`: keep Phase 1 verification proportionate under
  ADR-006. Discharged by `EP-M2` and the formal-verification decision below.
- `GAP-BASE`: reconcile the completed branch with canonical base naming and
  later tooling amendments. Assigned only to owner-gated future integration;
  this planning revision records evidence but does not discharge it.
- `GAP-REAL-TREE`: prove the real package configuration and actionable CI
  failure after 1.2.1, including application, ports, composition, and actual
  external import names. Explicitly deferred to 1.2.3.
- `GAP-SKIP-VISIBILITY`: require explicit non-skip and resolved-pin evidence
  when collecting current fixture proof. This revision records the limitation;
  changing test behaviour is not authorized.
- `GAP-EXIT2-WITNESS`: exit 2 and malformed-JSON branches are source-inspected,
  not exercised by the two fixture tests. Assign an executable invalid-input
  witness to 1.2.3 or a separately approved hardening task.
- `GAP-UNCLASSIFIED-IMPORTS`: the admitted model covers only endpoints assigned
  to an explicit or documented synthetic group. Current research did not prove
  classification of every external import; 1.2.3 must probe that behaviour.
- `GAP-FALLBACK-EQUIVALENCE`: the Import Linter contingency needs multiple
  directed contracts, configuration and diagnostic migration, and differential
  clean/dirty evidence before semantic parity can be claimed.

Trace links:

```plaintext
ROADMAP-1.0.1 -> stable ADR location
  -> tests/test_developer_docs.py::test_initial_adr_locations_exist
ROADMAP-1.1.3 + TDD-4/5/9/16 -> REQ-TOOL -> EP-M1
  -> tests/test_developer_docs.py::test_import_boundary_adr_is_accepted
  -> tests/test_developer_docs.py::test_import_boundary_adr_defines_hecate_decision
ROADMAP-1.1.1 + TDD-10 -> REQ-INWARD -> EP-M1
  -> ADR-004 production allowed lists for domain, ports and application
  -> ADR-004 markdown_parser auxiliary group as supporting external evidence
ROADMAP-1.1.3 -> REQ-FIXTURE -> EP-M2
  -> tests/test_import_boundary_fitness.py::test_clean_tree_passes_import_boundary_check
  -> tests/test_import_boundary_fitness.py::test_dirty_tree_fails_import_boundary_check
  -> current clean import witnesses and identical clean/dirty TOML comparison
ADR-006 -> REQ-PHASED-VERIFICATION -> EP-M2/EP-M3
  -> focused pytest evidence plus ordinary repository gates
TDD-18 + ROADMAP-1.1.3 -> REQ-DOCS -> EP-M3
  -> tests/test_developer_docs.py::test_import_boundary_adr_roadmap_item_is_closed
GAP-BASE -> owner option A/B/C/D -> future approved integration plan
GAP-REAL-TREE -> ROADMAP-1.2.3 -> future production-gate evidence
GAP-SKIP-VISIBILITY -> future approved verification task
  -> direct pytest -rs evidence with both tests PASSED and resolved pin recorded
GAP-EXIT2-WITNESS -> ROADMAP-1.2.3 or approved hardening
  -> invalid-config test exits 2 and fails the consumer harness
GAP-UNCLASSIFIED-IMPORTS -> ROADMAP-1.2.3
  -> explicit classification probe for every production external prefix
GAP-FALLBACK-EQUIVALENCE -> separately approved fallback activation
  -> directed contracts plus differential clean/dirty checker evidence
```

At every future milestone, check that requirements and trace links remain
current, the accepted inward rule is unchanged, no unapproved interface or
dependency appears, and no new trust or persisted-format boundary is implied.
If integration evidence falsifies these assumptions, set the new plan to
`BLOCKED`, record the deviation, and wait for owner acceptance.

## Verification plan

This revision introduces no production behaviour, executable helper, or formal
proof artefact. The lemma and invariants below are descriptive proof sketches,
not new formal claims. The original implementation used Red-Green-Refactor;
red/green transcripts are not retained in the repository, so this revision does
not fabricate exact failure counts or rerun completed work as though it were
new.

### Abstract model

Let `M` be the set of scanned Python modules and `X` the set of external import
prefixes. A modelled import is an edge `(importer, imported)` in `M × (M ∪ X)`
after Hecate's statically resolvable barrel expansion. Ordered configuration
prefixes classify each admitted endpoint into one core group (`domain`, `ports`,
`application`, `adapters`, `config`) or an auxiliary external group. Each
group declares an `allowed` relation.

`PRECONDITION-CLASSIFICATION`: every material endpoint must have a known
explicit or documented synthetic group. The current evidence does not establish
that `include_external_packages = true` classifies every possible external
import, so unclassified behaviour is `GAP-UNCLASSIFIED-IMPORTS`, not an
implicit allow or deny. The accepted production configuration has no
`ignore_imports` entries. Any future exemption set must be modelled explicitly
and constrained to composition or adapter sources.

For an admitted fixture, the configuration and package roots must exist and be
readable. A configuration or input error is not a clean result or a valid
boundary violation. Dynamic imports and the production tree are outside this
fixture model until separately approved work adds those witnesses.

The representation relation maps JSON string fields `importer` and `imported`
to an edge, `ok` to a Boolean, and `violations` to a list of objects.
Unasserted JSON fields are outside the consumer contract. The observed process
status is `uv`'s propagated status after a successful availability probe; a
later `uv` failure is not independently distinguished from Hecate exit 2.

The behavioural contract is finite and observable:

- clean fixture: exit 0, `ok is True`, and `violations == []`;
- dirty fixture: exit 1, `ok is False`, and the violation set contains both the
  domain-to-adapter and domain-to-external edges;
- exit 2 or malformed output: intended pytest harness failure, currently
  established by helper inspection rather than an executed invalid-input case;
- confirmed unavailable tool: existing skip behaviour, which must be visible in
  evidence and not mistaken for execution.

### Invariants and lemmas

- `INV-DIRECTION` (policy inspected; domain cases historically executed):
  every admitted edge from `domain`, `application`, or `ports` must name an
  ADR-004 allowed group. The dirty fixture establishes domain-to-adapter and
  domain-external rejection only. Application and ports violations are deferred.
- `INV-COMPOSITION` (design inspection; execution deferred): allowing `config`
  or a relevant adapter to import infrastructure must not grant that permission
  inward. Separate allow-lists support the design, but no composition fixture
  or production code establishes an executed positive composition witness.
- `INV-EXIT-0-1` (historically executed; current source inspected): the clean
  fixture yields `(0, true, [])`; the dirty fixture yields `(1, false, V)` with
  both expected edges in `V`. Fresh acceptance requires explicit `PASSED`
  observations because skipped tests do not discharge this invariant.
- `INV-EXIT-2` (source inspection only): `_run_import_boundary_check` intends
  exit 2 and malformed JSON to fail the harness regardless of payload. No test
  currently triggers either path; `GAP-EXIT2-WITNESS` records that limitation.
- `INV-DIAGNOSTIC-WITNESS` (historically executed; current imports confirmed):
  the dirty result names both module-dotted edges. Extra violations are
  allowed, so the claim is inclusion, not exact cardinality.
- `INV-SCOPE` (current planning gate): the working tree, index, untracked set,
  and final commit contain no change other than this ExecPlan. The combined Git
  controls in `Tolerances` provide the executable check.
- `L-FIXTURE-DISCRIMINATION` (finite integration argument): the clean fixture
  currently contains domain-to-ports and adapter-to-domain imports, the dirty
  fixture contains both forbidden imports, and their TOML files are identical.
  Together with historical 0/1 results, these witnesses support discrimination
  of the roadmap's minimal cases. They do not prove all Python syntax,
  application/ports failures, transitive reachability, or production policy.

No additional semantic lemma is required. In particular, no proof may claim
that the fixture establishes correctness of Hecate's parser, dynamic-import
detection, or the real tree.

### Axioms (trusted, not verified here)

- `AXIOM-HECATE`: the pinned Hecate revision implements its documented CLI,
  admitted group matching, JSON fields, and 0/1/2 exit contract. The repository
  tests the consumer boundary, not Hecate internals or every unclassified input.
- `AXIOM-UV`: `uv tool run --from git+https://...@<full-sha>` resolves the
  pinned source in an isolated Python 3.14 tool environment and normally
  propagates the checker status. This does not lock transitive dependencies or
  distinguish a later `uv` failure from Hecate exit 2.
- `AXIOM-PROBE`: the existing consumer assumes `hecate --version` is a valid
  availability probe. The pinned README retrieval did not independently
  document that option, so fresh evidence must record the actual probe result.
- `AXIOM-TOML`: the identical clean and dirty fixture TOML is interpreted
  according to Hecate's documented schema. No new repository-owned TOML
  validation is introduced; unknown or unclassified cases remain explicit gaps.
- `AXIOM-PYTEST`: pytest reports test failures and skips accurately, but a skip
  can still leave a successful process exit. Evidence therefore includes `-rs`
  and explicit `PASSED` observations.
- `AXIOM-PLATFORM`: the host and CI provide the required interpreter, network or
  cache access, and subprocess support. Unavailability is distinct from a
  boundary violation.
- `AXIOM-EXTERNAL-FALLBACK`: Import Linter's documented forbidden contract
  supports first-party source modules and top-level external forbidden modules
  when external packages are enabled. This does not establish the same directed
  relation, JSON diagnostics, or analysis semantics as Hecate. Activation needs
  multiple contracts and differential fixture proof under
  `GAP-FALLBACK-EQUIVALENCE`.

### Methods per obligation

`INV-DIRECTION` uses policy inspection plus the existing dirty fixture. The
artefacts are ADR-004's production configuration and
`tests/fixtures/import_boundary/dirty/`. The two domain edges are material
negative controls. Application, ports, unclassified imports, and production
prefixes remain deferred rather than implicitly verified.

`INV-COMPOSITION` receives design inspection only. There is no executable
composition witness. Task 1.2.3 must add a real composition-path consumer test
before claiming this invariant in production.

`INV-EXIT-0-1` and `INV-DIAGNOSTIC-WITNESS` use subprocess integration through
the real Hecate CLI. The clean case rejects false violations; the dirty case
rejects false clean outcomes and missing diagnostics. Fresh evidence requires
the provenance-safe command below, both tests `PASSED`, no `SKIPPED`, and the
resolved Makefile pin recorded. Additional violations and unasserted JSON
fields remain outside the contract.

`INV-EXIT-2` is source inspection only. An invalid configuration or malformed
JSON scenario must fail for the intended reason before that branch can be
called executed evidence. The proposed BDD scenario does not discharge it.

`L-FIXTURE-DISCRIMINATION` combines historical test outcomes with current
CodeGraph import evidence and the identical-TOML Git comparison. These checks
make the positive and negative fixtures non-vacuous for the named edges. Future
fixture edits must repeat all three checks and run both tests directly.

`INV-SCOPE` uses Git working-tree, index, untracked, and commit-path controls
plus documentation gates. Non-empty scoped diff/untracked output, porcelain
output naming another path, or a commit containing another path stops delivery.

Historical Red-Green-Refactor evidence is summarized rather than replayed. Red
was the missing ADR contract and fixture/pin behaviour before implementation;
green was the accepted ADR and both fixture tests passing; refactor and review
fixes were followed by focused and full gates. Exact historical test counts and
unabridged CI command text were not retained, so they are not acceptance claims
in this revision.

### Formal verification decision

Verus is not warranted. This work introduces no Rust extension logic, pure
repository-owned import classifier, unbounded algebraic property, or
contractual business rule requiring deductive proof. The assurance boundary is
an external CLI and fixture configuration, where executable integration tests
provide the relevant evidence. Verus would verify a mirror rather than Hecate's
actual parser and would add a production bridge without new assurance about the
external tool.

Kani and CrossHair are likewise unnecessary for this finite subprocess
contract. Hypothesis or proptest would matter if the repository later owns a
general import classifier or generated configuration transformation; no such
input space is introduced here. Rust `rstest`, `googletest`,
`pretty_assertions`, and `insta` do not apply because no Rust code changes.
Python syrupy snapshots are not required because no output format changes;
structured JSON assertions are more appropriate than snapshotting paths and
diagnostics. No proof command or `make verus` milestone is added.

### Suggested BDD features

No behavioural test or `pytest-bdd` dependency is added in this planning-only
revision. ADR-006 defers `pytest-bdd` until the applicable product surface and
1.2.2 dependency work exist. The existing pytest subprocess tests remain the
executable behavioural evidence for the checker consumer boundary.

If task 1.2.3 adopts BDD for the real-tree gate, the proposed feature path is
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
scenario to pass with none skipped. An unbound feature file is not behavioural
evidence.

## Plan of work

The original implementation steps are historical and complete. Do not execute
them again. The remaining planning milestone is `EP-M4`; integration and
production wiring are separate owner-approved work, not implied next steps.

### `EP-M1` Record and ratify the decision (historical)

Assigned `REQ-TOOL`, `REQ-INWARD`, and the policy portion of `REQ-DOCS`. The
existing ADR was completed in place, with Hecate primary, Import Linter
fallback, full-SHA isolation, five core groups, auxiliary external groups, and
exit semantics. Documentation tests were added before the corresponding ADR
changes under the original Red-Green-Refactor sequence.

Acceptance evidence `E1`: ADR-004 is accepted, and
`uv run pytest tests/test_developer_docs.py -v` reports
`test_import_boundary_adr_is_accepted` and
`test_import_boundary_adr_defines_hecate_decision` passing. Historical result:
the focused documentation tests passed on 2026-06-15; no exact count or fresh
run is claimed by this revision.

Conformance check: tool selection and dependency rule agree with technical
design §§4, 5, 9, and 16; no runtime interface or project dependency is added.

Recovery: not applicable to completed work. If new evidence invalidates the
ADR, open a deviation or ADR amendment rather than editing history in place.

Remaining gap: production-tree correctness is deliberately left to 1.2.3.

Compatibility decision: none; no public or persisted interface was introduced.

### `EP-M2` Prove clean and dirty fixture behaviour (historical)

Assigned `REQ-FIXTURE` and `REQ-PHASED-VERIFICATION`. The implementation added
the full-SHA Makefile reference, clean and dirty fixture trees and TOML files,
and subprocess pytest integration. It later made direct pytest and CI derive
the pin from the Makefile when the environment export is absent.

Acceptance evidence `E2`: run the provenance-safe focused command below and
expect two passing tests, with both Hecate cases explicitly `PASSED`, none
skipped, and the resolved source pin recorded. Historical result: both passed
on 2026-06-15 and after the 2026-06-16 CI fix. One-shot dirty evidence reported
both expected edges and `exit=1`. Current read-only checks confirm the clean
allowed imports, dirty forbidden imports, and identical fixture configurations;
no fresh Hecate run is claimed.

Conformance check: the fixture proves only the named capability; it creates no
real package and wires no real-source gate. Helper inspection intends exit 2 to
fail the harness, but no invalid-input execution is claimed.

Recovery: if Hecate is unavailable, record the skip and do not call it fresh
proof. Restore the known pin only through a reviewed change; never bypass the
fixture with a bare package install.

Remaining gaps: production configuration, dynamic imports, exact violation
cardinality, and stricter skip/pin-validation behaviour.

Compatibility decision: none; tests and tool variables are internal.

### `EP-M3` Align documentation and close the branch task (historical)

Assigned `REQ-DOCS`. The technical design's open-decision list, developers'
guide, contents index, and roadmap were updated. The full branch gates and
CodeRabbit reviews were recorded before PR delivery.

Acceptance evidence `E3`: sequential `make check-fmt`, `make markdownlint`,
`make nixie`, `make typecheck`, `make lint`, and `make test` passed during
2026-06-15/16 implementation and review. `make fmt` also passed in the original
run. Current-base success is not claimed.

Conformance check: roadmap 1.1.3 is checked only on the branch; 1.2.1, 1.2.2,
and 1.2.3 remain open; no user-guide change is needed.

Recovery: treat missing historical logs as a limitation, not a failure to be
hidden. Collect new evidence only when a new approved change requires it.

Remaining gap: integration with current `main` and its canonical ADR layout.

Compatibility decision: none.

### `EP-M4` Reconcile the plan without implementing (current)

Assigned `GAP-BASE` as recorded evidence only, plus `INV-SCOPE`. Revise this
file, run the Wyvern reconnaissance and six-expert design review, and apply
only plan edits. Verify the branch, base, PR states, and category measurements.
Deliver for explicit owner review without changing any other tracked or
untracked file.

Acceptance evidence `E4`: meet the normative `Validation and acceptance` list.
In particular, expert blockers are resolved, documentation gates pass, and the
working tree, index, untracked set, and commit contain only this ExecPlan. Keep
the planning commit local while PR #21 is open; no push, new PR, or PR #21 diff
change occurs without the exact owner approval phrase above.

Conformance check: the completed branch is not described as merged or present on
`main`; accepted ADR decisions remain intact; no new interface, dependency,
trust boundary, fixture, or roadmap status is introduced.

Recovery: use only the local pre-commit and unpushed-commit recovery commands in
`Idempotence and recovery`. No pushed-commit recovery is needed because this
revision does not publish.

Remaining gaps: owner integration decision, canonical-path reconciliation,
current-base gates, and all deferred roadmap work.

Compatibility decision: none.

## Milestones and plateaus

`EP-M1`, `EP-M2`, and `EP-M3` are coherent historical plateaus evidenced by the
accepted ADR, fixture tests, aligned docs, and recorded gates. They are safe
rollback references, not pending instructions. `EP-M4` is coherent only when
its diff is one ExecPlan and its documentation gates pass.

No milestone introduces compatibility aliases, dual ADRs, facade modules,
parallel import classifiers, migration wrappers, or temporary gates. The
pre-1.0 internal tool and test surfaces need no compatibility machinery. Any
future ADR path migration must update all affected consumers together and
preserve the canonical rename addendum; it must not leave duplicate decision
sources.

## Concrete steps

Run commands from the repository root. The current planning revision uses only
the following editing and documentation-gate sequence. Do not run the original
branch-renaming, dependency-pinning, fixture-creation, ADR-writing, roadmap,
CodeRabbit, or PR-creation steps as new work.

Confirm the adopted state before editing:

```bash
git branch --show-current
git status --short --branch
git rev-parse HEAD
git rev-parse origin/main
git merge-base HEAD origin/main
```

Expected initial observations for this revision were branch
`1-1-3-record-import-boundary-enforcement-decision`, clean tracking state, HEAD
`12f1674`, base `d57d551`, and merge base `28afd9f`. Later commits change HEAD;
record the new value rather than resetting to the old one.

Run formatting first, then checks sequentially in one fail-fast shell.
`make fmt` is mutating and must succeed before the checking gates begin.
`set -e` aborts on the first failure; `pipefail` preserves a failed command's
status through `tee`. Running the lines in separate shells would lose both the
variable and the fail-fast semantics.

```bash
set -euo pipefail
BRANCH=$(git branch --show-current)
BRANCH_SAFE=${BRANCH//\//-}
make fmt 2>&1 | tee "/tmp/fmt-prosidy-darn-${BRANCH_SAFE}.out"
make check-fmt 2>&1 | tee "/tmp/check-fmt-prosidy-darn-${BRANCH_SAFE}.out"
make markdownlint 2>&1 | tee "/tmp/markdownlint-prosidy-darn-${BRANCH_SAFE}.out"
make nixie 2>&1 | tee "/tmp/nixie-prosidy-darn-${BRANCH_SAFE}.out"
git diff --check
```

Expected result: every command exits 0, Markdown lint reports no violations,
diagram validation succeeds, and `git diff --check` prints nothing. Do not
claim a separate spelling result from this branch's `make markdownlint`. These
are local evidence commands; do not infer current CI coverage without
inspecting the integrated workflow. If the spelling gate regenerates
`typos.toml` on a revision where it is configured, restore it: dictionary
regeneration belongs to the repository's separate base-PR rule and violates
this revision's zero-file scope.

Before committing, run every working-tree, index, untracked, and porcelain
scope control in `Tolerances`. Non-empty scoped diff/untracked output or any
porcelain entry other than this ExecPlan stops delivery. After committing, run
`git diff-tree --no-commit-id --name-only -r HEAD` and expect only this
ExecPlan.

`make typecheck`, `make lint`, and `make test` are not applicable to this
single-file Markdown planning diff; they remain mandatory for any future code
change, alongside applicable Rust formatting, Clippy, and Whitaker gates.

For fresh fixture evidence under a separately approved verification task, run
this direct-pytest diagnostic with no environment pin override:

```bash
set -euo pipefail
BRANCH=$(git branch --show-current)
BRANCH_SAFE=${BRANCH//\//-}
LOG="/tmp/pytest-import-boundary-prosidy-darn-${BRANCH_SAFE}.out"
grep -nE '^HECATE_REF\s*\?=' Makefile
env -u HECATE_REF uv run pytest tests/test_import_boundary_fitness.py -v -rs 2>&1 \
  | tee "$LOG"
grep -F 'test_clean_tree_passes_import_boundary_check PASSED' "$LOG"
grep -F 'test_dirty_tree_fails_import_boundary_check PASSED' "$LOG"
if grep -F 'SKIPPED' "$LOG"; then
  printf '%s\n' 'fixture evidence contains a skip' >&2
  exit 1
fi
```

Expected result: the Makefile source pin is printed, both named tests appear as
`PASSED`, pytest reports two passed and zero skipped, and every assertion
command succeeds. A skip, exit 2, malformed JSON, or missing expected edge is
not fresh acceptance evidence. This direct-pytest command was not run during
planning and does not reproduce the `make test` or CI consumer paths.

The original full-gate order for implementation remains:

```plaintext
make fmt -> make check-fmt -> make markdownlint -> make nixie
-> make typecheck -> make lint -> make test
```

Do not parallelize gates for one candidate worktree. Keep their logs under
`/tmp`, and do not hide a failing exit status behind a successful `tee`.

## Validation and acceptance

The original task is accepted on this branch because the accepted ADR and its
policy tests exist, the clean and dirty fixture demonstrations exist and have
recorded passing evidence, roadmap 1.1.3 is checked on the branch, and the
historical implementation gates and reviews completed successfully. No claim is
made that this outcome has merged into `main`.

The 2026-12-09 planning revision is accepted only when:

- its working tree, index, untracked set, and final commit contain no change
  other than this ExecPlan;
- the stale `DRAFT` state and executable future milestones are replaced by
  explicit historical/current framing;
- prerequisites, sibling dependencies, deferrals, canonical ADR divergence,
  PR states, owner gates, and historical budget overage are recorded;
- the verification plan distinguishes current observations from historical
  evidence, includes non-vacuity controls, and explains why Verus and other
  stronger methods are not warranted;
- the six-expert review has no unaddressed blocker;
- `make fmt`, `make check-fmt`, `make markdownlint`, `make nixie`, and
  `git diff --check` pass sequentially without unrelated formatter churn;
- no implementation, rebase, merge, dependency change, roadmap edit, push, new
  PR, or PR #21 diff change is presented as approved.

There is no performance, security-scan, snapshot, Rust, or formal-proof
acceptance criterion for this planning-only revision. Any future code milestone
must restore the applicable unit, behavioural, integration, typecheck, lint,
formatting, and end-to-end requirements before it can be accepted.

## Idempotence and recovery

Read-only Git, CodeGraph, and documentation inspection can be repeated. The
documentation gates are safe to rerun apart from ignored caches and deliberate
formatting output. If `make fmt` changes any unrelated file, stop and restore
that file; do not broaden the commit.

For this revision, `START_SHA` is the full commit identified as `12f1674` in
`Artefacts and notes`. Before the planning commit, recovery is:

```bash
START_SHA=12f167437366a86ebe8d28febb5361373694b24b
git restore --source="$START_SHA" -- \
  docs/execplans/1-1-3-record-import-boundary-enforcement-decision.md
```

This discards only the planning revision. Check the path and diff before
running it. A later revision must record its own full start SHA rather than
reusing this one blindly.

To remove an unpushed planning commit while preserving its file edits for
inspection, first require a clean tree, exactly one commit since the start, and
the expected parent:

```bash
START_SHA=12f167437366a86ebe8d28febb5361373694b24b
test -z "$(git status --porcelain=v1 --untracked-files=all)"
test "$(git log --format=%H "$START_SHA"..HEAD | wc -l)" -eq 1
test "$(git rev-parse HEAD^)" = "$START_SHA"
git reset --mixed "$START_SHA"
```

Expected result: HEAD returns to `START_SHA`, the plan edit becomes unstaged,
and no other file changes. Stop if any precondition fails; never use `--hard`.
Do not reset after publication. Because this revision keeps the commit local,
no post-push revert is defined. If the owner later authorizes publication, its
execution record must account for the PR's eventual merge strategy; a squash or
rebase merge can remove the local commit identity from `main`.

If a future read-only preflight shows that `origin/main`, the remote task
branch, or PR #21 has changed, keep the commit local and ask for direction. Do
not fetch or push as a side effect of this revision, do not force-push, and do
not open a duplicate planning PR. If fixture tooling is unavailable during a
future approved check, retain the failure or visible skip and record it; never
convert it to a silent pass.

## Artefacts and notes

Historical Hecate pin:

```plaintext
46f8c8798e7a80a3a1ab5a13c2a000a4423ffc12
```

Historical one-shot dirty-fixture evidence from 2026-06-15:

```plaintext
fixture_pkg.fixture_domain.adapter_breach -> fixture_pkg.fixture_adapters.runtime
fixture_pkg.fixture_domain.external_breach -> pretend_framework
exit=1
```

Historical implementation measurements from `28afd9f..12f1674`:

```plaintext
27 files changed, 1146 insertions(+), 374 deletions(-)
code: 19 files, 314 net lines
configuration: 2 files, 60 net lines
documentation excluding ExecPlan: 5 files, 285 net lines
ExecPlan excluded: 453 additions, 340 deletions
```

Current planning observations from 2026-12-09:

```plaintext
branch and origin/task branch at reconnaissance:
12f167437366a86ebe8d28febb5361373694b24b
origin/main:
d57d55153f9e035a74b29ce393de22e6e02c2194
merge base:
28afd9fc73567c5de0369b3ce7f3af32eb1a80ff
PR #15: MERGED (planning)
PR #21: OPEN, non-draft (implementation)
```

Current fixture non-vacuity evidence:

```plaintext
clean fixture_domain/model.py -> fixture_ports.protocols
clean fixture_adapters/runtime.py -> fixture_domain.model
dirty fixture_domain/adapter_breach.py -> fixture_adapters.runtime
dirty fixture_domain/external_breach.py -> pretend_framework
clean hecate.toml identical to dirty hecate.toml (git diff --no-index exit 0)
```

No Hecate fixture test was run during this planning revision. The current
import inventory and configuration comparison do not replace that executable
evidence.

External references used for this revision:

- [Pinned Hecate README](https://raw.githubusercontent.com/leynos/hecate/46f8c8798e7a80a3a1ab5a13c2a000a4423ffc12/README.md):
  CLI and exit-code contract.
- [Import Linter forbidden contracts](https://import-linter.readthedocs.io/en/stable/contract_types/forbidden/):
  source, forbidden, and external-package semantics.
- [Import Linter release notes](https://import-linter.readthedocs.io/en/stable/release_notes/):
  version recency signal only; no dependency change is authorized.

The original research also used the Hecate configuration documentation, PyPI
`hecate` metadata, Import Linter and Tach documentation, Ruff TID251 docs, and
_Building Evolutionary Architectures_. The ADR remains the authoritative record
of the selected options and rationale.

Current revision gate transcripts and final commit identity must be recorded in
the PR or execution record when produced; transient `/tmp` logs are not
permanent repository artefacts.

## Interfaces and dependencies

This planning revision adds no runtime interface, Python module, Rust API,
dependency, workflow, or persisted format. It does not change
`docs/users-guide.md` because users observe no behaviour change.

The internal checker contract below is derived from ADR-004 and the assertions
in `tests/test_import_boundary_fitness.py`; it is not a new interface:

```plaintext
command: hecate check --config <path> --format json
configuration: [tool.hecate] has include_external_packages and ignore_imports;
               each group has name, prefixes and allowed
JSON: object with ok: boolean, violations: list[object]
violation: importer and imported are module-dotted strings
clean fixture: exit 0, ok = true, violations = []
dirty fixture: exit 1, ok = false, violations includes both expected edges
exit 2 or malformed output: intended consumer harness failure (inspected only)
```

Only those observed fields and cases are normative here. The production policy
currently has no `ignore_imports` exemptions. Other JSON metadata, transitive
analysis, dynamic imports, and arbitrary input behaviour remain outside this
contract.

The reuse policy reserves one future `make check-imports` target name and the
existing Hecate pin/command variables rather than adding a custom AST walker or
parallel policy. Task 1.2.3 creates the target, owns real-tree configuration
and import-name verification, and must exercise that target rather than only
the fixture helper's separately constructed command.

The planned Import Linter contingency is a command-level fallback, not a
capability-equivalent or drop-in replacement. Activation would require as many
`forbidden` contracts as needed to reproduce the directed relation:

- `domain` forbids `application`, `adapters`, `config`, and classified external
  infrastructure;
- `ports` forbids `application`, `adapters`, `config`, and classified external
  infrastructure;
- `application` forbids `adapters`, `config`, and classified external
  infrastructure;
- external packages are root-level names with
  `include_external_packages = True`.

Activation also requires configuration and diagnostic migration, reviewed
version selection, and differential clean/dirty evidence against both checkers.
Hecate-specific JSON assertions cannot be reused unchanged. The historical 2.11
research version and current 2.12 documentation observation are context only;
neither is a locked requirement or upgrade instruction.

## Revision note

- 2026-06-09: initial draft captured repository findings, Firecrawl tooling
  research, the first six-expert review, the approval gate, test-first ADR and
  fixture milestones, validation commands, and PR requirements.
- 2026-06-09: corrected interpreter framing for Python 3.14 and distinguished
  tool isolation from the managed PyPy lint tier.
- 2026-06-15/16: the implementation record shows approval, accepted ADR,
  fixtures, gates, review fixes, roadmap closure, push, and PR delivery; those
  events were previously absent from the revision note.
- 2026-12-09: adopted the existing branch and replaced stale `DRAFT` framing
  with separate historical implementation and current planning states. Added
  base/PR divergence, owner options, zero-change controls, conformance links,
  and a proof-sketch-first verification plan. The six-expert review prompted
  local-only publication, fail-fast gates, untracked-file controls, fixture
  witnesses, explicit evidence statuses, and fallback-equivalence limits. No
  code, ADR, guide, dependency, roadmap, or workflow changed. Gate evidence is
  recorded in `Progress`; real-tree enforcement remains deferred to 1.2.3.
