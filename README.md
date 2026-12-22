<p align="center">
  <a href="results/EXTERNAL_RECORDS_AUDIT.md"><img src="libero-pro-verification-banner.svg" alt="LIBERO-PRO: 93.80%, externally verified records, 17 of 17 checks passed" width="100%"></a>
</p>

<p align="center">
  <a href="results/EXTERNAL_RECORDS_AUDIT.md"><img src="https://img.shields.io/badge/Records-externally%20verified-16a34a?style=flat-square" alt="Externally verified records"></a>
  <a href="logs/external-records-audit.txt"><img src="https://img.shields.io/badge/Checks-17%2F17%20passed-0f766e?style=flat-square" alt="17 of 17 checks passed"></a>
  <a href="#score"><img src="https://img.shields.io/badge/LIBERO--PRO-93.80%25-6366f1?style=flat-square" alt="93.80 percent"></a>
  <a href="https://huggingface.co/datasets/Aarav111/HOS-LIBERO-Pro-Results"><img src="https://img.shields.io/badge/Data-Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face data"></a>
</p>

<p align="center">
  <a href="#score"><b>Score</b></a> &nbsp;|&nbsp;
  <a href="#external-records-verification"><b>Verification</b></a> &nbsp;|&nbsp;
  <a href="#check-it-yourself"><b>Run the checks</b></a> &nbsp;|&nbsp;
  <a href="#repository-map"><b>Files</b></a> &nbsp;|&nbsp;
  <a href="papers"><b>Paper</b></a> &nbsp;|&nbsp;
  <a href="#source-and-citation"><b>Source</b></a>
</p>

# LIBERO-PRO results — externally verified records

This repository contains the published K9D-v2 LIBERO-PRO records from the Humanoid Operating System (HOS), together with the material needed to inspect the result. The published records checker passed **17 of 17 checks** in a separate execution on 22 December 2026.

The external check verifies the consistency of the supplied records. It did not independently rerun the simulator episodes. Read the [audit report](results/EXTERNAL_RECORDS_AUDIT.md) and [full output](logs/external-records-audit.txt) for the scope and results.

## Score

| Measure | Result |
| --- | ---: |
| **Headline success rate** | **93.80%** |
| Successful episodes | **9,380 / 10,000** |
| Tasks | 200 |
| Starting setups per task | 50 |
| Cells | 20 |
| Published records checks | **17 / 17 passed** |

Every task is included in the headline. The repaired-task run is reported separately and does not contribute to 93.80%.

<p align="center">
  <a href="results/scorecard.svg"><img src="results/scorecard.svg" alt="Success rates for all 20 suite and perturbation cells" width="100%"></a>
</p>

| Suite | Environment | Language | Object | Swap | Task |
| --- | ---: | ---: | ---: | ---: | ---: |
| LIBERO-10 | 91.0% | 95.2% | 77.0% | 82.6% | 84.4% |
| Goal | 99.0% | 99.4% | 90.6% | 98.8% | 93.0% |
| Object | 89.2% | 100.0% | 98.6% | 100.0% | 100.0% |
| Spatial | 94.6% | 93.8% | 95.2% | 96.6% | 97.0% |

Each cell contains 500 episodes. Percentages are calculated from `official_eval.jsonl` in [results](results).

## External records verification

The published checker recomputed the score and checked the records in a separate environment. Its checks covered episode completeness, setup indices, score lines, per-task logs, frozen code hashes, sealed plans, first-frame lists and planner-call numbering.

| Evidence | What to inspect |
| --- | --- |
| [Audit report](results/EXTERNAL_RECORDS_AUDIT.md) | Date, checked commit and scope |
| [Checker output](logs/external-records-audit.txt) | All 17 checks and restart information |
| [Audit checklist](CHECKLIST.md) | Further questions for a reviewer |
| [File map](LIBERO-PRO-file-map.tsv) | Original paths, current paths and Git blob hashes |

The checker uses the published records and verification code. It does not establish that the physical or simulated episodes occurred as recorded, and it does not constitute laboratory certification.

## Check it yourself

### 1. Check this repository's records

Clone this repository, then run from its root with Python 3.

```bash
python3 code/audit_local.py
```

The helper checks the Git blob hashes of the inputs used by the published checker, reconstructs its expected layout in a temporary directory, and runs it. The expected summary is **17 of 17 checks passed**. No simulator or GPU is needed for this records check.

### 2. Check the upstream records

```bash
bash verify.sh
```

This script clones the upstream HOS repository into `src/` if it is absent and runs its published checker. It checks the upstream copy, which can change over time.

### 3. Rerun a simulator cell

```bash
bash rerun_cell.sh libero_goal sem
```

The rerun requires the simulator dependencies and LIBERO-PRO task files. See [RERUN.md](code/RERUN.md) and the [task dataset](https://huggingface.co/datasets/zhouxueyang/LIBERO-Pro). A cell contains 500 episodes. Compare the resulting episode records with the published results.

## Protocol and interpretation

K9D-v2 used colour and simulator depth images. The planner was called 69 times before the run and no model was called during the episodes. The recorded run included five zero-score tasks. Three defective tasks have a separate repaired run.

The depth input matters when comparing this result with colour-only systems. Review the [run protocol](results/OFFICIAL_RUN_PROTOCOL.md), [write-up](papers/K9D-v2__README.md) and [paper](papers/K9D-v2_paper_One_Look_Is_All_You_Need.pdf) for the full method and limitations.

## Repository map

| Folder | Contents |
| --- | --- |
| [code/](code) | Frozen code, checker, rerun tools and environment files |
| [logs/](logs) | Evaluation logs, stopped-run records and audit output |
| [papers/](papers) | Paper, report and original write-up |
| [results/](results) | Episode results, manifests, plans, proof material and scorecard |
| [videos/](videos) | Published episode and summary videos |

The five folders are flat. Some filenames retain prefixes to distinguish files that shared a name. The [file map](LIBERO-PRO-file-map.tsv) records their original locations.

---

## Source and citation

- [Humanoid Operating System](https://github.com/Aarav-111/Humanoid-Operating-System)
- [Original LIBERO-PRO benchmark directory](https://github.com/Aarav-111/Humanoid-Operating-System/tree/main/Benchmarks/LIBERO-PRO)
- [HOS LIBERO-PRO results on Hugging Face](https://huggingface.co/datasets/Aarav111/HOS-LIBERO-Pro-Results)
- [Preprint on arXiv](https://arxiv.org/abs/2612.08663)

For methodology and citation details, see the [paper](papers/K9D-v2_paper_One_Look_Is_All_You_Need.md). When citing the verification, include the [audit report](results/EXTERNAL_RECORDS_AUDIT.md) and the commit you checked.
