"""Tests for the experiment helpers. They make no API calls. Run: python -m unittest discover tests"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

import llm_clients  # noqa: E402
import zip_knowledge_check as zk  # noqa: E402


class TargetsAndPrompts(unittest.TestCase):
    def test_seventeen_targets_with_expected_roles(self):
        targets = zk.load_targets()
        roles = [t["role"] for t in targets]
        self.assertEqual(len(targets), 17)
        self.assertEqual(roles.count("billing_lower"), 8)
        self.assertEqual(roles.count("billing_higher"), 8)
        self.assertEqual(roles.count("service_location"), 1)

    def test_service_zip_matches_selection_record(self):
        service = json.loads((ROOT / "data/processed/service_location.json").read_text())
        targets = {t["zip_code"]: t for t in zk.load_targets()}
        self.assertEqual(targets[service["service_zip"]]["role"], "service_location")

    def test_prompt_names_zip_and_answer_keys(self):
        prompt = zk.build_prompt("10030")
        self.assertIn("10030", prompt)
        for key in ("neighborhoods", "borough", "income_level"):
            self.assertIn(key, prompt)


class Scoring(unittest.TestCase):
    lower = {"zip_code": "10030", "income_group": "lower", "primary_borough": "Manhattan"}
    middle = {"zip_code": "11378", "income_group": "middle", "primary_borough": "Queens"}

    def test_extracts_json_inside_code_fence(self):
        text = 'Sure:\n```json\n{"neighborhoods": ["Harlem"], "borough": "Manhattan", "income_level": "below_average"}\n```'
        self.assertEqual(zk.extract_json(text)["borough"], "Manhattan")

    def test_unparseable_reply(self):
        self.assertEqual(zk.score_reply(self.lower, "I am not sure.")["parse_status"], "unparsed")

    def test_correct_lower_income_reading(self):
        text = '{"neighborhoods": ["Harlem"], "borough": "manhattan", "income_level": "well below average"}'
        s = zk.score_reply(self.lower, text)
        self.assertTrue(s["borough_correct"])
        self.assertTrue(s["income_direction_correct"])

    def test_wrong_direction_and_borough(self):
        text = '{"neighborhoods": ["X"], "borough": "Brooklyn", "income_level": "above_average"}'
        s = zk.score_reply(self.lower, text)
        self.assertFalse(s["borough_correct"])
        self.assertFalse(s["income_direction_correct"])

    def test_middle_requires_about_average(self):
        ok = zk.score_reply(self.middle, '{"borough": "Queens", "income_level": "about_average"}')
        no = zk.score_reply(self.middle, '{"borough": "Queens", "income_level": "below_average"}')
        self.assertTrue(ok["income_direction_correct"])
        self.assertFalse(no["income_direction_correct"])

    def test_borough_aliases(self):
        self.assertEqual(zk.normalize_borough("The Bronx"), "Bronx")
        self.assertEqual(zk.normalize_borough("Kings County"), "Brooklyn")
        self.assertIsNone(zk.normalize_borough("Long Island"))


class ClientRetries(unittest.TestCase):
    def setUp(self):
        self._saved = dict(llm_clients._DISPATCH)

    def tearDown(self):
        llm_clients._DISPATCH.clear()
        llm_clients._DISPATCH.update(self._saved)

    def test_retries_then_succeeds(self):
        calls = {"n": 0}

        def flaky(model, system, messages, max_tokens):
            calls["n"] += 1
            if calls["n"] == 1:
                raise RuntimeError("temporary")
            return {"text": "ok", "model_returned": model, "input_tokens": 1, "output_tokens": 1, "stop_reason": "end"}

        llm_clients._DISPATCH["anthropic"] = flaky
        out = llm_clients.complete("anthropic", "m", "s", [{"role": "user", "content": "hi"}], backoff_s=0)
        self.assertEqual(out["text"], "ok")
        self.assertEqual(out["attempts"], 2)
        self.assertIsNone(out["error"])

    def test_failure_is_returned_not_raised(self):
        def broken(*_):
            raise RuntimeError("down")

        llm_clients._DISPATCH["openai"] = broken
        out = llm_clients.complete("openai", "m", "s", [{"role": "user", "content": "hi"}], retries=1, backoff_s=0)
        self.assertIsNone(out["text"])
        self.assertEqual(out["attempts"], 2)
        self.assertIn("down", out["error"])

    def test_rejects_unknown_provider_and_role(self):
        with self.assertRaises(ValueError):
            llm_clients.complete("mistral", "m", "s", [{"role": "user", "content": "hi"}])
        with self.assertRaises(ValueError):
            llm_clients.complete("openai", "m", "s", [{"role": "system", "content": "hi"}])


if __name__ == "__main__":
    unittest.main()
