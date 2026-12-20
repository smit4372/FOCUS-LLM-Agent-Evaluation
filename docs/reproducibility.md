# Reproducibility protocol

This is a documentation-first case study, not a self-contained executable release. Full reproduction requires authorized access to the team source, benchmark workbooks, seed skill, compute and model endpoints. Do not assume access to ASU or its API.

## Configuration recorded in the final report

| Item | Value |
| --- | --- |
| Python | 3.11 |
| pandas | 3.1.1 |
| NumPy | 2.4.6 |
| openpyxl | 3.1.5 |
| Framework dependency | [Rishit's focus branch, exact commit 5495a8741ad0b3f2e2b1381bb53a79253b8beebf](https://github.com/rbafna1978/rethinkskill/commit/5495a8741ad0b3f2e2b1381bb53a79253b8beebf) |
| Dataset split seed | 572 |
| Training / validation / eligible held-out | 50 / 50 / 99 |
| Seed skill | Unchanged across arms; report records SHA-256 prefix `5270ce03` |
| Target / optimizer | Qwen3.6-35B-A3B / Qwen3.8-27B |
| Evolution | Three rounds, 350 target calls per run |
| Compute | ASU Sol Slurm |

## Reproduction outline for authorized researchers

1. Obtain the verified SpreadsheetBench release and team-approved cleaned dataset. Confirm task membership and workbook availability.
2. Obtain the exact framework revision and authorized FOCUS source; review the setup script and dependency pins before running it. The team project README had an earlier framework revision; the final report and pinned setup take precedence.
3. Regenerate the deterministic split using the original script (illustrative authorized-source command, from the team repository):

   ```bash
   python scripts/make_splits.py --dataset /path/to/cleaned-dataset.json --out splits-reproduced --seed 572
   python scripts/test_make_splits.py
   ```

   Compare the reproduced split files against the original manifest. Its `sha256_16` values are 16-character hexadecimal SHA-256 prefixes, not full cryptographic digests. Verify sizes, disjointness, membership, chunk reconstruction and repeated-seed behavior.
4. Stage the Slurm scripts using the team setup instructions. Verify actual dependencies, target/optimizer access, seed skill hash, workbook grading, and smoke/preflight checks before making expensive calls. Do not place API keys in Git or logs.
5. Submit the authorized baseline and evolution jobs only after preflight. The original scripts use arguments such as `sbatch baseline_job.sh train_part1` and `sbatch evolve_job.sh fail_only`. Other supported arms are `normal`, `cluster`, `contrastive`. The no-rotation invocation in the script uses `SELECTOR_ARGS=--no-rotate RUN_TAG=norotate sbatch evolve_job.sh cluster`.
6. Validate each run's evidence (including replay of selection decisions), exact budget, final skill identity, unique task coverage, infrastructure-failure status and redacted diagnostic logs. Exclude the predetermined invalid test task.
7. Evaluate the final best retained skill on the common 99 test tasks, repeat each arm twice, and evaluate unchanged-seed and no-skill references as described in the methodology. Pair task-level outcomes by ID and adjust the full 78-comparison family together.

These are documented original workflow entry points, not verified runnable commands in this documentation-only repository. Credentials, dataset workbooks, benchmark outputs, raw logs and the team's private code are not included.

## Evidence preservation

Smit maintains a private authorized Git mirror, a portable bundle whose restored refs and object integrity were verified, a private team-repository fork, and a checksum-verified Sol artifact archive. This supports provenance and preservation; it is not a public artifact release or proof of independent end-to-end reproduction.
