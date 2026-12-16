#!/usr/bin/env python3
"""Tests for tic_counter.py. Run: python scripts/test_tic_counter.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
COUNTER = os.path.join(HERE, "tic_counter.py")


def run(text, mode="fiction"):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(text)
        path = f.name
    try:
        out = subprocess.run([sys.executable, COUNTER, path, "--json", "--mode", mode],
                             capture_output=True, text=True, check=True).stdout
    finally:
        os.unlink(path)
    return json.loads(out)


def pivots(text):
    r = run(text)
    return round(r["contrastive_pivots_per_1000"] * r["words"] / 1000)


class Pivots(unittest.TestCase):
    def test_classic(self):
        self.assertEqual(pivots("It wasn't fear. It was something older."), 1)

    def test_curly_apostrophe(self):
        self.assertEqual(pivots("It wasn\u2019t fear. It was something older."), 1)

    def test_semicolon(self):
        self.assertEqual(pivots("It wasn't fear; it was something older."), 1)

    def test_colon(self):
        self.assertEqual(pivots("It was not fear: it was grief."), 1)

    def test_not_but(self):
        self.assertEqual(pivots("It was not fear but grief."), 1)

    def test_replacement_pivot(self):
        self.assertEqual(pivots("The anger had passed; the older hurt remained."), 1)

    def test_one_pivot_counts_once(self):
        self.assertEqual(pivots("The anger had passed; the older hurt remained and stayed."), 1)

    def test_plain_negation_is_not_a_pivot(self):
        self.assertEqual(pivots("He was not afraid. He stood and watched the platform. Then he walked away."), 0)

    def test_did_not_then_new_sentence_is_not_a_pivot(self):
        self.assertEqual(pivots("The reader learns they did not happen. That is a small betrayal."), 0)

    def test_does_not_answer_colon_is_not_a_pivot(self):
        self.assertEqual(pivots("One question the ledger does not answer: it records the narrator saying cousin."), 0)

    def test_not_just_semicolon(self):
        self.assertEqual(pivots("It was not just the cold; it was the quiet."), 1)

    def test_plain_semicolon_is_not_a_pivot(self):
        self.assertEqual(pivots("The pipes ticked; a van changed down for the hill."), 0)


class OtherPatterns(unittest.TestCase):
    def test_curly_stock_phrase(self):
        r = run("She couldn\u2019t help but stare.")
        self.assertGreater(r["stock_phrases_per_1000"], 0)

    def test_stock_phrase_straight(self):
        r = run("Her heart hammered.")
        self.assertGreater(r["stock_phrases_per_1000"], 0)

    def test_dash_interrupt_not_counted_in_fiction(self):
        r = run('"I only wanted\u2014" "Don\u2019t."')
        self.assertEqual(r["em_dashes_per_1000"], 0)

    def test_dash_connector_counted(self):
        r = run("He waited \u2014 and waited \u2014 and left.")
        self.assertGreater(r["em_dashes_per_1000"], 0)

    def test_prose_mode_counts_every_dash(self):
        r = run('"I only wanted\u2014"', mode="prose")
        self.assertGreater(r["em_dashes_per_1000"], 0)

    def test_dash_connector_reported_separately(self):
        r = run("He waited \u2014 and waited.", mode="prose")
        self.assertEqual(r["dash_connectors"], 1)

    def test_tight_em_dash_is_not_a_connector(self):
        r = run("He waited\u2014his hand on the rail.", mode="prose")
        self.assertEqual(r["dash_connectors"], 0)


class TriadsAndClosers(unittest.TestCase):
    def test_triad_candidate(self):
        r = run("He was tired, hungry, and cold.")
        self.assertGreater(r["triad_candidates_per_1000"], 0)

    def test_two_item_list_is_not_a_triad(self):
        r = run("He was tired and cold.")
        self.assertEqual(r["triad_candidates_per_1000"], 0)

    def test_short_closer_found(self):
        r = run("She packed the bag and went down the stairs to the street.\n\nNothing would be the same.")
        self.assertEqual(r["short_paragraph_closers"], 0)  # single-sentence paragraph is not a closer
        r = run("She packed the bag and went down the stairs to the street. Nothing would change.")
        self.assertEqual(r["short_paragraph_closers"], 1)

    def test_long_final_sentence_is_not_a_closer(self):
        r = run("She packed the bag. She went down the stairs and out into the street where the van waited.")
        self.assertEqual(r["short_paragraph_closers"], 0)

    def test_scene_endings_listed_and_notes_skipped(self):
        r = run("She left the room.\n\n---\n\nHe stayed behind.\n\n---\n\nNotes: Added a name.")
        self.assertEqual(r["scene_final_sentences"], ["She left the room.", "He stayed behind."])


class CleanText(unittest.TestCase):
    def test_clean_paragraph_is_clean(self):
        r = run("The pipes ticked. A van on Quarry Street changed down for the hill, and Mara counted the cases "
                "from the doorway, seven in all, the sixth standing open a hand's width.")
        self.assertEqual(r["contrastive_pivots_per_1000"], 0)
        self.assertEqual(r["stock_phrases_per_1000"], 0)
        self.assertEqual(r["default_name_mentions"], 0)



    def test_rules_not_counted_as_words(self):
        r = run("One two three.\n\n---\n\nFour five.")
        self.assertEqual(r["words"], 5)

    def test_italicized_notes_skipped_in_scene_endings_and_prose_words(self):
        r = run("She left the room.\n\n---\n\n*Notes: Added a name.*")
        self.assertEqual(r["scene_final_sentences"], ["She left the room."])
        self.assertEqual(r["prose_words"], 4)

    def test_paragraph_length_variation_reported(self):
        r = run("One two.\n\nOne two three four five six seven eight nine ten.")
        self.assertGreater(r["paragraph_length_variation"], 0)
        self.assertGreater(r["paragraph_length_mean"], 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
