# External records audit

**Result — 17 of 17 published checks passed.**

On 22 December 2026, the published `code/verify.py` checker was executed in a separate environment against the records in [commit `cea58bd07a72`](https://github.com/mathewtonycodes/Humanoid-Operating-System-Libero-PRO-Results-Verification/commit/cea58bd07a72cf6ce9aaab3d2605b5124b0c083a). The required files were fetched from this repository and their Git blob hashes were checked against the file map.

The checker recomputed **9,380 / 10,000 = 93.80%**, checked episode coverage, matched the per-task logs, compared code manifests and frozen-code hashes, and checked the seals and planner record. See the [complete output](../logs/external-records-audit.txt).

## Scope

This was an execution of the project's published records checker. It establishes consistency of the checked records and hashes. No simulator episodes were independently rerun, and this report does not establish certification or endorsement by Tony Labs or any other laboratory.

## Repeat the check

From a checkout of this repository, run `python3 code/audit_local.py`. The helper verifies the Git blob hashes of the files used by the checker, reconstructs its expected directory layout temporarily, and runs the checker. Python 3 is sufficient.
