# Architecture and system boundaries

FOCUS adapts an existing skill-evolution framework rather than training the agent or optimizer. A skill is a Markdown instruction document. The experimental variable is the subset of training trajectories sent to the optimizer.

## Components

| Component | Responsibility |
| --- | --- |
| Split generator and manifest | Deterministically samples from cleaned SpreadsheetBench tasks, preserves instruction-type balance and produces task ID files with truncated SHA-256 verification |
| Target agent | Qwen3.6-35B-A3B receives skill, workbook preview and natural-language task; produces Python code |
| Execution harness | Checks isolation rules, runs generated code in an isolated child process with a 120-second limit, and records outcomes |
| Spreadsheet grader | Compares the specified cells of the output workbook against the reference; all compared cells must match for task success |
| Feedback selector | Applies Normal, Fail-only, Cluster or Contrastive policy to allowed training feedback. External selector input/output uses a versioned JSON contract. |
| Optimizer | Qwen3.8-27B proposes add, delete, replace or noop operations and candidate skill text |
| Validation gate | Retains candidate as current skill if validation accuracy is no worse than current; updates best retained skill only on strict improvement |
| Evaluation and analysis | Evaluates selected best skill on the common 99 eligible held-out tasks; aligns predictions by task ID for paired analysis |

## Execution and evidence

The initial and candidate validations use the same 50 validation tasks, separate from the 50 training tasks. The held-out set is not used to choose updates. The selection contract records chosen IDs and is replayed during evidence validation. API credentials are excluded from the external selector environment.

The team fixed the early environment drift, pinned dependencies and framework revision, retained error messages in feedback, and improved framework robustness. Rishit's public fork implements external selector hooks, run-validation fixes, retry behavior, error redaction and grader changes. Smit's team-repository changes concern split generation, dependency pins, baseline execution and validation; they do not implement the upstream engine.

The final report uses framework commit [5495a87](https://github.com/rbafna1978/rethinkskill/commit/5495a8741ad0b3f2e2b1381bb53a79253b8beebf), not the earlier commit named in the original team README.

See the system flow diagram in the [README](../README.md), and [experimental methodology](experimental-methodology.md).
