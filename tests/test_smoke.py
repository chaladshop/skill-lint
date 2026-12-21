import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
r = subprocess.run([sys.executable, str(ROOT / "skill_lint.py"), "repo", str(ROOT)], capture_output=True, text=True)
assert r.returncode == 0, r.stdout + r.stderr
d = json.loads(r.stdout)
assert d["pass"] and d["avg_score"] >= 90
print("skill-lint smoke ok (2 tests)")
