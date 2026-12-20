# FOCUS — Failure-Oriented Clustering for Updating Skills

**A research engineering case study on reproducible LLM-agent evaluation.**

Arizona State University · Graduate research project · Fall 2026

**Research team:** Rishit Bafna, Aditya Gabani, Smit Desai, and Ridham Shah.

This portfolio documents a four-person research project investigating whether selecting related failure trajectories helps a spreadsheet-editing agent evolve a reusable natural-language skill. It is not a standalone implementation of RethinkSkill or a claim of sole authorship. My work focused on dataset infrastructure, reproducibility, HPC baseline evaluation, and failure analysis.

## Research question

Does giving a skill optimizer a focused group of failures (with or without similar successful examples) improve held-out accuracy compared with sending all feedback or all failures?

We compared four selection policies in a common RethinkSkill-based evolution loop. The target agent and optimizer were frozen; only the text of the skill changed.

## System and experimental design

```mermaid
flowchart TD
    D["SpreadsheetBench: 394 cleaned tasks"] --> S["Deterministic stratified split"]
    S --> T["Training: 50"]
    S --> V["Validation: 50"]
    S --> H["Held-out: 100 selected / 99 eligible"]
    K["Current skill"] --> A["Frozen target agent"]
    T --> A
    A --> E["Python execution and workbook grader"]
    E --> F["Feedback selector: Normal / Fail-only / Cluster / Contrastive"]
    F --> O["Frozen optimizer proposes skill edit"]
    O --> G["Validation gate"]
    V --> G
    G --> K
    G --> B["Best retained skill"]
    B --> X["Final held-out evaluation"]
    H --> X
    X --> R["Paired statistical analysis"]
```

Each evolution run consists of initial validation plus three rounds with 50 training and 50 validation target-agent calls: **350 calls per run**, or **2,800 across the eight main runs**, excluding held-out evaluations and ablations. All four strategies used the same split, model pair, pinned environment, initial skill and call budget.

| Feedback strategy | Optimizer receives |
| --- | --- |
| Normal | All training trajectories |
| Fail-only | All failed trajectories |
| Cluster | One rule-based failure cluster, rotating across keys when possible |
| Contrastive | The selected cluster plus similar successful trajectories, when available |

## Results

![Held-out accuracy for two runs per strategy, with task-bootstrap intervals and unchanged-seed and no-skill references](assets/results/held-out-accuracy.png)

| Strategy | Run 1 (solved / 99) | Run 2 (solved / 99) |
| --- | ---: | ---: |
| Normal | 33 (33.3%) | 28 (28.3%) |
| Fail-only | **41 (41.4%)** | 25 (25.3%) |
| Cluster | 22 (22.2%) | **30 (30.3%)** |
| Contrastive | 19 (19.2%) | 12 (12.1%) |

The unchanged seed skill solved 11, 20 and 11 tasks across three evaluations; the independent no-skill reference solved 10/99 (10.1%). Six of eight evolved skills exceeded the strongest unchanged-seed run. Two no-rotation Cluster ablations solved 24 and 23 tasks.

**Finding:** Fail-only had the best observed single run, but Cluster did not significantly outperform Normal or Fail-only. Contrastive was the weakest arm in both runs. A paired exact McNemar analysis with Holm correction across 78 comparisons found no significant difference among Normal, Fail-only, Cluster and no-rotation Cluster. The leading strategy changed between repetitions; our results do not establish a causally superior feedback policy.

See [full results and statistical interpretation](docs/results.md).

## My contributions — Smit Desai

- Implemented and tested an AI-assisted deterministic splitting workflow for 200 selected tasks (50 train, 50 validation, 100 test) from 394 cleaned tasks. The workflow stratifies by instruction type, checks disjointness and creates hash-based split manifests.
- Standardized a Slurm baseline workflow, pinned pandas and NumPy, and added dependency, runtime and result-validation checks. Investigated workbook-preview, execution and coverage problems using actual logs and AI assistance.
- Executed and validated the no-skill held-out baseline on all 99 eligible tasks (10 solved), with evidence and coverage checks; investigated potential credential leakage before handoff.
- Led an AI-assisted diagnostic categorization of 45 preliminary failed training cases and documented annotation limitations. These are exploratory labels, not a gold-standard clustering benchmark.
- Drafted and revised the data, experimental setup, reproducibility, evaluation and baseline sections of the final team report, with AI assistance.

The original merged [dataset PR #1](https://github.com/rbafna1978/focus-cse572/pull/1), [environment PR #2](https://github.com/rbafna1978/focus-cse572/pull/2), and [baseline handoff commit](https://github.com/rbafna1978/focus-cse572/commit/ab3b5a48e7b75f6dd9415ce8fc8c305319237048) are private evidence links and require authorized repository access. See [contribution attribution](CONTRIBUTIONS.md) for boundaries and team responsibilities.

## Engineering challenges

- Environment drift and missing dependencies corrupted early experimental comparisons. The team treated the initial runs as diagnostic rather than pooling them with corrected results.
- A verifier's broad failure category hid different root causes, motivating richer execution-error feedback and an auditable external selector.
- Validating a complete, common held-out task set was essential: one invalid selected test task was excluded, leaving 99 eligible tasks across evaluations.
- Repeated runs showed substantial variability even under identical configurations. This motivated paired testing and cautious interpretation.

## Technology

Python 3.11 · Slurm / ASU Sol HPC · pandas · NumPy · openpyxl · Git/GitHub · SpreadsheetBench · RethinkSkill · Qwen3.6-35B-A3B (target) · Qwen3.8-27B (optimizer)

## Documentation

- [Architecture and system boundaries](docs/architecture.md)
- [Experimental methodology](docs/experimental-methodology.md)
- [Results, aggregate data and statistics](docs/results.md)
- [Reproducibility protocol](docs/reproducibility.md)
- [Limitations and negative findings](docs/limitations.md)
- [Contributor attribution and evidence](CONTRIBUTIONS.md)

## Attribution and access

FOCUS used the [upstream RethinkSkill framework](https://github.com/HKUST-KnowComp/rethinkskill) and [Rishit Bafna's adapted fork](https://github.com/rbafna1978/rethinkskill), pinned in the final study at [5495a8741ad0b3f2e2b1381bb53a79253b8beebf](https://github.com/rbafna1978/rethinkskill/commit/5495a8741ad0b3f2e2b1381bb53a79253b8beebf). The benchmark is [SpreadsheetBench](https://arxiv.org/abs/2406.14991). The [original FOCUS team repository](https://github.com/rbafna1978/focus-cse572) and [my preservation fork](https://github.com/smit4372/FOCUS-Research) are private; access requires authorization.

This case study summarizes the team final report, *FOCUS — Failure-Oriented Clustering for Updating Skills* (Bafna, Gabani, Desai, Shah, 2026), rather than redistributing team source, benchmark workbooks, raw run traces or the original report PDF. The upstream framework uses MIT licensing; that license does not automatically license the team's separate research materials. No license for redistributing the team project is asserted here.
