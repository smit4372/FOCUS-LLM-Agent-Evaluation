# Contribution attribution

FOCUS was a collaborative academic research project at Arizona State University in Fall 2026. All four members are authors of the final report; experimental findings are team outcomes.

## Smit Desai — individual work

| Area | Deliverable / responsibility | Supporting evidence | Attribution |
| --- | --- | --- | --- |
| Dataset reproducibility | Stratified fixed-seed (572) selection of 200 tasks; 50 train, 50 validation, 100 test; deterministic chunk files and disjointness/coverage checks | [Merged PR #1](https://github.com/rbafna1978/focus-cse572/pull/1), [020bc8d3](https://github.com/rbafna1978/focus-cse572/commit/020bc8d3cbbf36ddc50094fc1cf39667fd8fb065); `scripts/make_splits.py`, `scripts/test_make_splits.py`, `splits/` | Direct contribution, from an already-cleaned dataset |
| Integrity and tests | Split manifest contains 16-hex-character prefixes of SHA-256 hashes; tests cover sizes, task membership, non-overlap, chunk reconstruction, seed sensitivity and order-independent splitting | PR #1 and implementation | Direct contribution |
| Environment and HPC | pandas 3.1.1 / NumPy 2.4.6 pins, baseline Slurm job, runtime and validation checks, diagnostic evidence retention | [Merged PR #2](https://github.com/rbafna1978/focus-cse572/pull/2), [d7908107](https://github.com/rbafna1978/focus-cse572/commit/d790810727fda0fe26c984a6bb34ce7cd3d1e8a9); `sol/setup_once.sh`, `sol/baseline_job.sh` | Direct contribution; Rishit subsequently pinned the final fork commit and adjusted timeout/cleanup |
| Baseline execution | Preliminary training and held-out baseline workflow; final no-skill result: 10/99, with 99 unique records and validation checks reported | Team final report §§ 4.6–5.1; [handoff commit ab3b5a48](https://github.com/rbafna1978/focus-cse572/commit/ab3b5a48e7b75f6dd9415ce8fc8c305319237048); Sol execution and handoff artifacts | Baseline responsibility corroborated; eight main evolution runs were orchestrated by Rishit |
| Failure investigation | AI-assisted analysis of 45 preliminary training failures, assignment of diagnostic categories, investigation of runtime/coverage issues and credential leakage | Final report §§ 5.3 and 6.4; handoff commit; team assignment and completion records | Diagnostic analysis, not human-only independent annotation or framework-patch authorship |
| Research report | Data, experimental setup, corrected environment, budget, held-out evaluation, seed and no-skill references, limitations of failure analysis, and editing for redundancy | Team task assignment and completion records (Dec 3), final report | Individual writing/revision responsibility, with AI assistance |

**AI assistance:** Claude and GPT supported script generation, failure classification, investigation, and report drafting. Smit directed the assigned workflow, supplied diagnostic evidence, executed and validated the experiments, and submitted the deliverables. We do not describe these outputs as independently hand-written or the 45 diagnoses as entirely unaided human annotations. The report uses the phrase manual analysis, but the personal portfolio clarifies that the classification process was AI-assisted. An independent annotation-agreement study was not conducted.

## Team contribution matrix

| Contributor | Work area and tasks | Evidence and scope |
| --- | --- | --- |
| Rishit Bafna | Adapted RethinkSkill for FOCUS: retry handling, selector contract/arm integration, redacted failure-error retention, validation fixes, grader/preview improvements; rule-based selector and experiment scripts; main evolution runs, test evaluation, no-rotate orchestration and McNemar analysis; abstract, introduction, conclusion and final editorial review | [Framework comparison](https://github.com/rbafna1978/rethinkskill/compare/main...focus), team commits (`6739c3c2`, `c9314ada`, `5d56faca`), task tracker and team communication. Upstream researchers created RethinkSkill, not Rishit. |
| Aditya Gabani | Feedback-selection and clustering methodology; investigated embedding-based clustering (draft reviewed, not the final selector); assigned methods/discussion, cluster review and ablation reporting | Team task tracker and final-report communication. Exact implementation authorship of individual final analysis elements is not established; do not attribute execution of the ablation runs to Aditya based on assignment alone. |
| Smit Desai | Dataset split reproducibility, HPC environment and baseline workflows, no-skill baseline, AI-assisted failure analysis and selected report sections | PRs #1–2, handoff commit, Sol artifacts and team completion records |
| Ridham Shah | Scoring machinery, task-bootstrap uncertainty, paired comparisons, visualization and results reporting | [PR #3](https://github.com/rbafna1978/focus-cse572/pull/3) (open at audit); team communication confirms result-table and figure contributions. The earlier PR covers 11 evaluations/55 comparisons; the final study covers 13 evaluations/78 comparisons, including Rishit's updated statistical output. |
| All four authors | Research design, interpretation and final paper; collective experimental findings | Final report and team records |

Git commits and pull requests corroborate engineering deliverables, but do not fully represent experimental execution, meetings, research design or report revisions. The private repository and supporting evidence require authorized access; neither raw PR discussions nor handoffs are redistributed here.

## Evidence boundary

The 41.4% best held-out result, 2,800 evolution-phase main-run calls, repeated comparison and 78 statistical tests are **team-level results**. They are not metrics of Smit's sole implementation or execution. The no-skill baseline and dataset infrastructure are the clearest individual quantified outcomes.
