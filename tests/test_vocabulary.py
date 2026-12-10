import importlib.util, json, pathlib, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("cv", ROOT / "scripts" / "check_status_vocabulary.py")
cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
VOC = json.loads((ROOT / "status-vocabulary.json").read_text(encoding="utf-8"))


class Vocabulary(unittest.TestCase):
    def test_legacy_targets_are_canonical_or_reviewed(self):
        canon = set(VOC["status"]) | set(VOC["outcome"])
        for token, v in VOC["legacy"].items():
            if v["kind"] == "automatica":
                self.assertIn(v["to"], canon, token)
            else:
                self.assertTrue(any(t.strip() in canon for t in v["to"].split("|")), token)
            self.assertNotIn(token, canon)

    def test_status_and_outcome_do_not_overlap(self):
        self.assertFalse(set(VOC["status"]) & set(VOC["outcome"]))

    def test_scan_finds_legacy_and_ignores_canonical(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "a.md").write_text("BLOCCATA_DA_FONTI e BLOCCATO_DA_FONTI, NON_VERIFICATO", encoding="utf-8")
            hits = cv.scan(d, VOC["legacy"])
        self.assertEqual(set(hits), {"BLOCCATA_DA_FONTI", "NON_VERIFICATO"})

    def test_strict_exit_code(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "a.md").write_text("LACUNA_EVIDENZA", encoding="utf-8")
            self.assertEqual(cv.main(["x", d]), 0)
            self.assertEqual(cv.main(["x", d, "--strict"]), 1)


if __name__ == "__main__":
    unittest.main()
