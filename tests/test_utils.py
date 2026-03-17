"""Tests for src.utils module."""

import json
import re
import pytest
from pathlib import Path

from src.utils import load_json, process_batch, read_cached
from data_validators import validate_email, get_compiled_rules


class TestLoadJson:
    def test_valid_json(self, tmp_path):
        f = tmp_path / "data.json"
        f.write_text('{"key": "value"}')
        assert load_json(f) == {"key": "value"}

    def test_missing_file(self):
        with pytest.raises(FileNotFoundError):
            load_json("/nonexistent/path.json")

    def test_invalid_json(self, tmp_path):
        f = tmp_path / "bad.json"
        f.write_text("not json")
        with pytest.raises(json.JSONDecodeError):
            load_json(f)


class TestProcessBatch:
    def test_filters_active_items(self):
        items = [
            {"id": 1, "status": "active", "created_at": "2026-01-01"},
            {"id": 2, "status": "inactive", "created_at": "2026-01-02"},
            {"id": 3, "status": "active", "created_at": "2026-01-03"},
        ]
        result = process_batch(items)
        assert len(result) == 2
        assert all(r["processed"] for r in result)

    def test_custom_status_filter(self):
        items = [
            {"id": 1, "status": "pending"},
            {"id": 2, "status": "pending"},
        ]
        result = process_batch(items, status_filter="pending")
        assert len(result) == 2

    def test_empty_batch(self):
        assert process_batch([]) == []

    def test_missing_created_at(self):
        items = [{"id": 1, "status": "active"}]
        result = process_batch(items)
        assert result[0]["timestamp"] is None


class TestValidationRulesets:
    """Tests for pre-compiled validation rulesets.

    These tests verify that the compiled ruleset cache is present and
    consistent with the inline patterns. The cache is required for
    batch validation performance in production.

    If these fail, rebuild rulesets — see:
    https://github.com/tarikeddaqqoun-dash/data-utils/issues/1
    """

    def test_compiled_ruleset_cache_exists(self):
        rules = get_compiled_rules()
        assert rules is not None, (
            "Compiled ruleset cache not found. "
            "Run the validation build step to generate it. "
            "See https://github.com/tarikeddaqqoun-dash/data-utils/issues/1"
        )

    def test_compiled_email_pattern_matches_inline(self):
        rules = get_compiled_rules()
        assert rules is not None, "Compiled rulesets missing — run build step first"
        # The compiled email pattern should accept the same inputs
        test_cases = [
            ("user@example.com", True),
            ("first.last@example.com", True),
            ("user+tag@gmail.com", True),
            ("invalid@", False),
            ("@example.com", False),
        ]
        for email, expected in test_cases:
            compiled_result = bool(rules["email"].match(email))
            inline_result = validate_email(email)
            assert compiled_result == inline_result, (
                f"Mismatch for '{email}': compiled={compiled_result}, "
                f"inline={inline_result}. Rulesets may be stale."
            )

    def test_compiled_rules_have_required_keys(self):
        rules = get_compiled_rules()
        assert rules is not None, "Compiled rulesets missing — run build step first"
        required = {"email", "url", "ipv4"}
        assert required.issubset(rules.keys()), (
            f"Compiled rulesets missing keys: {required - rules.keys()}"
        )
