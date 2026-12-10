import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ENTRY = Path(__file__).resolve().parents[1] / "skills/jk-mots-model-workflow/scripts/check_motion_set.py"
spec = importlib.util.spec_from_file_location("motion_set", ENTRY)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class MotionSetTests(unittest.TestCase):
    def test_preserves_threshold_failure_and_coverage_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sith").mkdir()
            (root / "sith/__init__.py").write_text("")
            (root / "sith/motion.py").write_text(
                "import json, sys\nfrom pathlib import Path\n"
                "job=json.loads(Path(sys.argv[1]).read_text())\n"
                "print(json.dumps({'status':job['result'],'findings':job['findings']}))\n"
                "sys.exit(0 if job['result']=='within_limits' else 1)\n"
            )
            cases = {}
            for status in ("within_limits", "over_limits", "insufficient_coverage"):
                path = root / (status + ".json")
                path.write_text(json.dumps({"operation": "body", "limits": {"depthAboveStand": .001},
                                            "result": status, "findings": [{"frame": 18}]}))
                cases[status] = path.name
            manifest = root / "all.json"
            manifest.write_text(json.dumps({"cases": cases}))
            result = runner.run_set(manifest, root, 10)
            self.assertEqual(result["status"], "inspect_cases")
            for status in cases:
                self.assertEqual(result["cases"][status]["report"], {"status": status, "findings": [{"frame": 18}]})
            manifest.write_text(json.dumps({"cases": {"clean": "within_limits.json"}}))
            self.assertEqual(runner.run_set(manifest, root, 10)["status"], "within_limits")

    def test_missing_limits_cannot_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "cases.json"
            manifest.write_text('{"cases":{"stance":"body.json"}}')
            (root / "body.json").write_text('{"operation":"body"}')
            with self.assertRaisesRegex(ValueError, "explicit limits"):
                runner.run_set(manifest, root, 1)

