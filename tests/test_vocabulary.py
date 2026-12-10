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


class Exceptions(unittest.TestCase):
    def _repo(self, files, ignore=None):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup)
        for name, text in files.items():
            p = pathlib.Path(d.name) / name; p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        if ignore is not None:
            (pathlib.Path(d.name) / ".status-vocabulary-ignore.json").write_text(json.dumps(ignore), encoding="utf-8")
        return d.name

    def test_feminine_variants_detected_but_not_inside_non_verificata(self):
        d = self._repo({"a.md": "VERIFICATA, DICHIARATA, NON_VERIFICATA"})
        self.assertEqual(set(cv.scan(d, VOC["legacy"])), {"VERIFICATA", "DICHIARATA", "NON_VERIFICATA"})
        self.assertEqual(set(cv.scan(self._repo({"b.md": "NON_VERIFICATA"}), VOC["legacy"])), {"NON_VERIFICATA"})

    def test_exception_covers_matching_path_and_token(self):
        d = self._repo({"core/x.json": "NON_VERIFICATO", "s/SKILL.md": "NON_VERIFICATO"},
                       {"exceptions": [{"token": "NON_VERIFICATO", "path": "core/*.json", "reason": "contratto dati"}]})
        exc, errs = cv.load_exceptions(d)
        rem, excluded, unused = cv.apply_exceptions(cv.scan(d, VOC["legacy"]), exc)
        self.assertEqual((errs, excluded, unused), ([], 1, []))
        self.assertEqual(rem, {"NON_VERIFICATO": {"s/SKILL.md": 1}})

    def test_exception_requires_reason(self):
        d = self._repo({"a.md": "x"}, {"exceptions": [{"path": "a.md", "reason": " "}]})
        exc, errs = cv.load_exceptions(d)
        self.assertEqual(exc, []); self.assertEqual(len(errs), 1)

    def test_unused_exception_fails_strict(self):
        d = self._repo({"a.md": "ok"}, {"exceptions": [{"path": "zzz/*", "reason": "vecchia"}]})
        self.assertEqual(cv.main(["x", d]), 0)
        self.assertEqual(cv.main(["x", d, "--strict"]), 1)

    def test_strict_passes_when_all_covered(self):
        d = self._repo({"core/x.json": "NON_VERIFICATO"},
                       {"exceptions": [{"token": "NON_VERIFICATO", "path": "core/x.json", "reason": "contratto dati"}]})
        self.assertEqual(cv.main(["x", d, "--strict"]), 0)


class SpaceVariants(unittest.TestCase):
    def test_space_and_da_verificare_detected(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "a.md").write_text("NON VERIFICATA, NON VERIFICATO e DA_VERIFICARE; ok VERIFICATO", encoding="utf-8")
            hits = cv.scan(d, VOC["legacy"])
        self.assertEqual(set(hits), {"NON VERIFICATA", "NON VERIFICATO", "DA_VERIFICARE"})

    def test_space_variant_not_split_into_verificata(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / "a.md").write_text("NON VERIFICATA", encoding="utf-8")
            self.assertEqual(set(cv.scan(d, VOC["legacy"])), {"NON VERIFICATA"})
