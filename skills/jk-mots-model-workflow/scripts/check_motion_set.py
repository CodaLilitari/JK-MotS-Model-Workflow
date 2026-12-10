"""Gate a set of native body and crossfade jobs on their declared project limits."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def run_set(manifest, fork, timeout):
    data = json.loads(manifest.read_text(encoding="utf-8-sig"))
    cases = data["cases"]
    if not isinstance(cases, dict) or not cases:
        raise ValueError("Supply a nonempty 'cases' mapping from case names to job paths.")
    results = {}
    for name, relative in cases.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Every case needs a name.")
        if not isinstance(relative, str):
            raise ValueError(f"{name}: expected a job path")
        path = (manifest.parent / relative).resolve()
        payload = path.read_bytes()
        job = json.loads(payload)
        if job.get("operation") not in ("body", "whirl") or not job.get("limits"):
            raise ValueError(f"{name}: select a body or whirl audit with explicit limits.")
        command = [sys.executable, "-m", "sith.motion", str(path)]
        try:
            run = subprocess.run(command, cwd=fork, capture_output=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            result = {"status": "error", "message": "Case exceeded its timeout."}
        else:
            stream = run.stdout if run.returncode in (0, 1) else run.stderr
            try:
                result = json.loads(stream)
                if not isinstance(result, dict):
                    raise ValueError("expected an object")
            except (UnicodeError, ValueError):
                result = {"status": "error", "message": stream.decode(errors="replace")[-1500:]}
            if (run.returncode == 0) != (result.get("status") == "within_limits"):
                result = {"status": "error", "message": "Unexpected audit exit/status combination.", "report": result}
        results[name] = {"job": relative, "job_sha256": hashlib.sha256(payload).hexdigest(), "report": result}
    passed = all(r["report"].get("status") == "within_limits" for r in results.values())
    return {"status": "within_limits" if passed else "inspect_cases", "cases": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--fork", type=Path, required=True, help="Blender-Sith checkout containing sith/motion.py")
    parser.add_argument("--timeout", type=int, default=300, help="Seconds per audit case")
    args = parser.parse_args()
    try:
        if not (args.fork / "sith" / "motion.py").is_file() or args.timeout <= 0:
            raise ValueError("Use a fork checkout with sith/motion.py and a positive timeout.")
        result = run_set(args.manifest, args.fork, args.timeout)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "within_limits" else 1


if __name__ == "__main__":
    raise SystemExit(main())

