# Experimental methodology

## Dataset and evaluation

SpreadsheetBench verified release: 400 tasks. Six missing required workbook pairs were removed by the team, leaving 394 cleaned tasks. The deterministic generator uses seed 572 and stratifies by instruction type.

| Instruction type | Cleaned | Train | Validation | Selected test |
| --- | ---: | ---: | ---: | ---: |
| Cell-level | 269 | 34 | 34 | 69 |
| Sheet-level | 125 | 16 | 16 | 31 |
| Total | 394 | 50 | 50 | 100 |

The remaining 194 cleaned tasks were not selected. One selected sheet-level test task (ID 130-9) had an unparseable answer range and was excluded; held-out evaluation used the same 99 eligible tasks (69 cell-level, 30 sheet-level). Task success means every compared answer cell matches. Hard accuracy is the proportion solved.

## Controlled evolution

- Target agent: Qwen3.6-35B-A3B; optimizer: Qwen3.8-27B; both frozen.
- Shared unchanged seed skill, fixed task split, execution environment, grader and validation gate.
- Initial validation of 50 tasks, then three rounds of 50 training and 50 validation executions; 350 target-agent calls and three optimizer calls per run.
- Two independent runs for each of four feedback strategies: 8 × 350 = 2,800 main evolution-phase target-agent calls. This excludes final evaluation, seed references, no-skill baseline and ablations.

| Arm | Selection behavior |
| --- | --- |
| Normal | All training feedback |
| Fail-only | All failed training feedback |
| Cluster | Failed trajectories grouped by rule-based key: unusable code, rejected code, timeout, exception type, or normalized verifier reason. Select largest unused group when possible, falling back to largest; ties resolved alphabetically. With fewer than three failures, keep all. |
| Contrastive | Add successful trajectories to the selected group based on Jaccard similarity of task instruction words; deduplicate selected successes. |

The final selector does not use text embeddings or HDBSCAN. These were explored/planned, not implemented as the evaluated final method. A no-rotation ablation always selects the largest cluster irrespective of previous use, with two additional evolution runs.

## Study outcomes and analysis

The unchanged seed was evaluated three times and a minimal-instruction no-skill reference once on the same 99 test tasks. Eight main evolved skills and two ablation skills were separately evaluated. Thirteen seed/evolved/ablation evaluations form the paired comparison family; no-skill is a descriptive reference outside it.

Percentile bootstrap intervals use 20,000 task resamples with replacement, seed 572. Exact two-sided McNemar comparisons align task IDs and use discordant solved/failed outcomes. Holm correction controls the family-wise error rate over all 78 pairs at 0.05. See [results](results.md).

## Why early runs were not pooled

The first diagnostic runs had missing pandas and broad verifier categories that concealed execution errors. The experiment was repeated under the corrected, standardized setup, with generated-code error details available to the optimizer. This changed the shared configuration, so those early runs are not final comparative evidence.

Source: team final report, §§ 3–5.
