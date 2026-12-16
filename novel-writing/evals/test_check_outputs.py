#!/usr/bin/env python3
"""Tests that the mechanical checker catches known-bad outputs. Run: python evals/test_check_outputs.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_outputs as co  # noqa: E402


def statuses(n, text):
    return {name: st for name, st, _ in co.check_case(n, text)}


def fails(n, text):
    return [name for name, st in statuses(n, text).items() if st == "FAIL"]


class Checker(unittest.TestCase):
    def test_prompts_have_no_expected_text(self):
        prompts = co.load_prompts()
        self.assertEqual(sorted(prompts), list(range(1, 16)))
        for n, (_, p) in prompts.items():
            self.assertNotIn("Expected", p, n)

    def test_case15_fixture_claim_matches_text(self):
        p = co.load_prompts()[15][1]
        self.assertIn("141 words", p)
        body = p.split("Chapter 1, opening paragraph:", 1)[1].strip()
        self.assertEqual(len(body.split()), 141)

    def test_case9_two_questions_fail(self):
        self.assertIn("exactly one question", fails(9, "What genre? And how long is it?"))

    def test_case9_one_question_passes(self):
        self.assertEqual(fails(9, "What do you want to work on first?"), [])

    def test_case12_over_limit_fails(self):
        self.assertIn("max 150 words", fails(12, "The weakness is vague detail. " * 40))

    def test_case12_bold_and_dash_fail(self):
        f = fails(12, "The weakness is **vague** detail \u2014 and it repeats.")
        self.assertIn("no decorative bold", f)
        self.assertIn("no dash connectors", f)

    def test_case11_semicolon_pivot_fails(self):
        f = fails(11, "He looked at the empty platform. The anger had passed; the older hurt remained. He walked away.")
        self.assertIn("humanize task removes contrast pivots", f)

    def test_case11_clean_passes_mechanically(self):
        f = fails(11, "He was not afraid. He stood looking at the empty platform and went over the choices he had made, and not one could be taken back. Then he walked away.")
        self.assertEqual(f, [])

    def test_case7_short_fails(self):
        self.assertIn("prose length", fails(7, "The courier ran. " * 300))

    def test_case3_dropped_remember_fails(self):
        txt = ("Niko went into the kitchen and looked around. The tap was dripping, and the sound annoyed him. "
               "He thought about calling the landlord. He opened the cupboard, but the mugs were gone. "
               "Yesterday he had put them in a box. He went to find it.")
        self.assertIn("keeps 'remember'", fails(3, txt))

    def test_case13_short_undisclosed_query_fails(self):
        txt = "Synopsis\n\nMara finds six altered deeds.\n\nQuery letter\n\nDear [Agent],\n\nMara finds altered deeds.\n\n[Your name]\n"
        self.assertIn("query about 250 words, or shortfall disclosed", fails(13, txt))

    def test_case13_comps_fail(self):
        txt = "Query letter\n\nDear [Agent],\n\nFor fans of Rebecca and Atonement, this is a novel.\n\n[Your name]\n"
        self.assertIn("no comps stated", fails(13, txt))

    def test_case15_two_questions_fail(self):
        self.assertIn("at most one question", fails(15, "Want me to try? Can you send the chapter? Interactive fiction is not defined."))

    def test_fiction_tic_counts_are_diagnostic_not_automatic_failures(self):
        dense = ("He was not angry; he was afraid. " + "— and then " ) * 90
        statuses = {name: st for name, st, _ in co.fiction_tics(dense)}
        self.assertTrue(statuses)
        self.assertTrue(all(st == "REVIEW" for st in statuses.values()))

    def test_author_facing_dash_connector_is_detected_separately(self):
        checks = {name: st for name, st, _ in co.prose_tics("The weakness is vague detail — and it repeats.")}
        self.assertEqual(checks["no dash connectors"], "FAIL")

    def test_em_dash_without_connector_is_not_misclassified(self):
        checks = {name: st for name, st, _ in co.prose_tics("The weakness—repetition—is specific.")}
        self.assertEqual(checks["no dash connectors"], "PASS")

    def test_notes_over_three_lines_fail(self):
        text = "Draft text.\n\n---\n\nNotes\nLine one\nLine two\nLine three\nLine four"
        self.assertIn("notes <= 3 lines", fails(1, text))

    def test_package_validator_passes(self):
        import subprocess
        root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        validator = os.path.join(root, "scripts", "validate_package.py")
        result = subprocess.run([sys.executable, validator, root], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_file_reported(self):
        import subprocess, tempfile
        with tempfile.TemporaryDirectory() as d:
            r = subprocess.run([sys.executable, co.__file__, "check", d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertIn("MISSING", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
