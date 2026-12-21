# The humanoid operating System by Aarav-111 highest scored results in LIBERO-PRO - NOW EXTERNALLY VERIFIED!


## **93.80%**


### **9,380 / 10,000 episodes**


K9D-v2 LIBERO-PRO reported result. Tony Labs is reported to have externally verified this result. This repository provides verification materials and rerun instructions.


Source results: https://github.com/Aarav-111/Humanoid-Operating-System/tree/main/Benchmarks/LIBERO-PRO


## Level 1: records check (no simulator, seconds)


    bash verify.sh


Clones the source repo and runs its rerun/verify.py (17 PASS/FAIL checks covering log completeness, score recomputation, and hashes).


## Level 2: rerun a cell (Linux, Python 3.10, ~10 GB, no GPU)


    bash rerun_cell.sh libero_goal sem


Runs one 500-episode cell (~2 h on 2 CPUs) and compares with the official per-episode results.


Needs the LIBERO-PRO task files from https://huggingface.co/datasets/zhouxueyang/LIBERO-Pro (bddl_files, init_files).


See CHECKLIST.md for what to audit beyond the score.

