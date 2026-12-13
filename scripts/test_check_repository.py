"""Regression checks for the evidence metadata validator."""

import copy
import json
import unittest

from check_repository import REGISTRY, check_registry


class EvidenceRegistryTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_existing_registry(self):
        self.assertEqual(check_registry(self.data), [])

    def test_unpinned_source(self):
        self.data["records"][0]["commit"] = "main"
        self.assertTrue(check_registry(self.data))

    def test_inconsistent_source_url(self):
        self.data["records"][0]["source_url"] += "-incorrect"
        self.assertTrue(check_registry(self.data))

    def test_missing_translation(self):
        del self.data["records"][0]["finding"]["ru"]
        self.assertTrue(check_registry(self.data))

    def test_duplicate_record(self):
        self.data["records"].append(copy.deepcopy(self.data["records"][0]))
        self.assertTrue(check_registry(self.data))

    def test_reproduced_without_baseline(self):
        record = next(item for item in self.data["records"] if item["status"] == "reproduced")
        record["test"]["baseline_exit"] = 0
        self.assertTrue(check_registry(self.data))

    def test_failed_candidate_cannot_be_reported_as_pass(self):
        record = next(item for item in self.data["records"] if item["status"] == "reproduced")
        record["test"]["candidate_exit"] = 1
        self.assertTrue(check_registry(self.data))

    def test_static_review_cannot_claim_tested_fix(self):
        self.data["records"][0]["verification"] = "baseline_failed_candidate_passed"
        self.assertTrue(check_registry(self.data))

    def test_invalid_root(self):
        self.assertTrue(check_registry([]))
