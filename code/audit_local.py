#!/usr/bin/env python3
"""Run the published records checker against this repository's flat folders."""
import csv
import hashlib
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "results/official_eval.jsonl", "results/SCORE.txt",
    "logs/eval_logs.tar.gz", "results/manifest_start.json",
    "results/manifest_end.json", "code/K9D-v2_frozen_code.zip",
    "code/SHA256SUMS.txt", "proof/SEAL.txt", "proof/plans_official.json",
    "proof/plans_official.samples.json", "proof/plans_official_repaired.json",
    "proof/plans_official_repaired.samples.json", "proof/first_frames_sha256.txt",
    "proof/planner_usage.jsonl", "results/run_log.txt",
)

def safe_path(value):
    p = PurePosixPath(value)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError(f"Unsafe path: {value}")
    return p

def git_blob_sha(path):
    h = hashlib.sha1(f"blob {path.stat().st_size}\0".encode())
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    with (ROOT / "LIBERO-PRO-file-map.tsv").open(newline="") as f:
        mapping = {r["source_path"]: (r["destination_path"], r["git_blob_sha"])
                   for r in csv.DictReader(f, delimiter="\t")}
    def checked(source):
        dest, expected = mapping["K9D-v2/" + source]
        path = ROOT.joinpath(*safe_path(dest).parts)
        if git_blob_sha(path) != expected:
            raise ValueError(f"Git blob hash mismatch: {dest}")
        return path
    checker = checked("rerun/verify.py")
    with tempfile.TemporaryDirectory(prefix="libero-records-") as tmp:
        root = Path(tmp)
        for source in REQUIRED:
            original = checked(source)
            target = root.joinpath(*safe_path(source).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.symlink(original, target)
            except OSError:
                shutil.copyfile(original, target)
        return subprocess.run([sys.executable, str(checker), "--root", str(root)]).returncode

if __name__ == "__main__":
    sys.exit(main())
