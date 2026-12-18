#!/usr/bin/env python3
"""Check duplicated skill and learning-log copies have not drifted."""
import hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HOME=Path.home()
PAIRS=[
 (ROOT/"skills/cnk_consulting_executive_search/SKILL.md", HOME/"workspace/custom-skills/cnk_consulting_executive_search/SKILL.md"),
 (ROOT/"skills/cnk_consulting_executive_search/skill.yaml", HOME/"workspace/custom-skills/cnk_consulting_executive_search/skill.yaml"),
 (ROOT/"docs/learning-log.md", ROOT/"skills/cnk_consulting_executive_search/references/learning-log.md"),
 (ROOT/"docs/learning-log.md", HOME/"workspace/custom-skills/cnk_consulting_executive_search/references/learning-log.md"),
]
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "missing"
def main():
    bad=0
    for left,right in PAIRS:
        ok=digest(left)==digest(right)
        print(("OK " if ok else "DRIFT ")+f"{left} <> {right}")
        bad+=0 if ok else 1
    return 1 if bad else 0
if __name__=="__main__": raise SystemExit(main())
