# Final experimental results

All 14 rows below use the same 99 eligible held-out test tasks. Values are transcribed from Table 3 of the team final report; the separate no-skill reference is excluded from the 13-run significance family.

![Held-out accuracy with task-bootstrap intervals for the four feedback arms and no-rotation ablation](../assets/results/held-out-accuracy.png)

| ID | Condition | Solved / 99 | Accuracy | 95% task-bootstrap CI |
| --- | --- | ---: | ---: | --- |
| SA | Unchanged seed A | 11 | 11.1% | 5.1–17.2% |
| SB | Unchanged seed B | 20 | 20.2% | 12.1–28.3% |
| SC | Unchanged seed C | 11 | 11.1% | 5.1–17.2% |
| N1 | Normal 1 | 33 | 33.3% | 24.2–42.4% |
| F1 | Fail-only 1 | 41 | 41.4% | 32.3–51.5% |
| C1 | Cluster 1 | 22 | 22.2% | 14.1–30.3% |
| X1 | Contrastive 1 | 19 | 19.2% | 12.1–27.3% |
| N2 | Normal 2 | 28 | 28.3% | 19.2–37.4% |
| F2 | Fail-only 2 | 25 | 25.3% | 17.2–34.3% |
| C2 | Cluster 2 | 30 | 30.3% | 21.2–39.4% |
| X2 | Contrastive 2 | 12 | 12.1% | 6.1–19.2% |
| NR1 | No-rotation 1 | 24 | 24.2% | 16.2–33.3% |
| NR2 | No-rotation 2 | 23 | 23.2%* | 15.2–31.3% |
| NS | No skill | 10 | 10.1% | 5.1–16.2% |

*The report table prints 23.3% for 23/99; the exact fraction rounds to 23.2% at one decimal. The aggregate CSV uses the recomputed accuracy and preserves the reported percentage in a separate column.*

[Download aggregate CSV](../assets/results/held-out-results.csv). This contains only aggregate report-derived counts and intervals, not task-level data.

## Interpretation

- Best observed accuracy: 41/99 (41.4%), Fail-only run 1. Cluster led run 2 with 30/99 (30.3%).
- Six of eight evolved skills exceeded the strongest unchanged-seed result (20/99); both Contrastive runs failed to exceed that reference. Contrastive ranked last among the four strategies in both repetitions.
- Two-run descriptive means: Fail-only 33.3%, Normal 30.8%, Cluster 26.3%, Contrastive 15.7%. These are descriptive averages of repeated skill evaluations, not pooled independent task samples.
- Fail-only varied by 16 solved tasks across its two runs, underscoring run-to-run variability.

## Statistical findings

There were 13 evaluations in the inferential family: 8 main evolved skills, 3 unchanged-seed evaluations and 2 no-rotation evaluations. The 13 × 12 / 2 = 78 exact paired McNemar tests were adjusted together with Holm correction (family-wise alpha 0.05). Eleven pairs were significant after correction according to the report. No corrected comparison among Normal, Fail-only, Cluster and No-rotation Cluster was significant. Neither no-rotation run significantly differed from any other run.

Fail-only run 1 versus Cluster run 1 had raw p = 0.0013 and Holm-adjusted p = 0.087 (not significant). Failure to reject a difference is not proof of equality or equivalence.

Confidence intervals are 95% task-bootstrap intervals conditional on the observed run and skill; they do not quantify between-run uncertainty. Two runs per strategy are insufficient for strong run-level confidence claims.

## Negative findings and ablation

The proposed rule-based clustering strategy did not significantly improve performance over Normal or Fail-only. Feedback-set size, cluster coherence, and contrastive pairing are plausible factors, but the experiment did not independently manipulate these factors. The no-rotation ablation did not demonstrably improve the default Cluster strategy.

Source: final report, Table 3 and §§ 5–6.
