from support_triage.validator import validate_input
import pytest


def test_valid_message():
    result = validate_input("My order hasn't arrived")
    assert result == "My order hasn't arrived"


def test_strips_whitespace():
    result = validate_input("  My order hasn't arrived  ")
    assert result == "My order hasn't arrived"


def test_rejects_empty_string():
    with pytest.raises(ValueError):
        validate_input("")


def test_rejects_whitespace_only():
    with pytest.raises(ValueError):
        validate_input("   ")


def test_rejects_non_string_input():
    with pytest.raises(TypeError):
        validate_input(123)
