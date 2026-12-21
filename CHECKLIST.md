# Audit checklist

- [ ] verify.py prints PASS for all 17 checks
- [ ] Score recomputed: 9,380 / 10,000 = 93.80% (mean of 20 suite x perturbation cells)
- [ ] Code hash (64 files) matches results/manifest_start.json
- [ ] Sealed plans match proof/SEAL.txt
- [ ] First-frame hashes match (rerun/compare_frames.py)
- [ ] Sampled cell rerun: success rate close to official; note per-episode agreement
- [ ] Depth used (camera_depths=True): result is colour+depth, not comparable to colour-only VLAs
- [ ] 3 defective tasks counted as 0 in headline (repaired run reported separately)
- [ ] libero_pro_dirty flag: confirm task files are the unmodified Hugging Face release
- [ ] 94 process kills during the run and 1 episode recorded as failure: review logs/watchdog.log
- [ ] Plans made from episode-0 first frame; development used the same 200 tasks on random layouts
