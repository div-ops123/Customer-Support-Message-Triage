import pytest
from pydantic import ValidationError

from support_triage.schemas import TriageOutput


def test_valid_output():
    data = {
        "category": "order_issue",
        "priority": "high",
        "summary": "Customer has not received their order.",
    }

    result = TriageOutput.model_validate(data)

    assert result.category == "order_issue"
    assert result.priority == "high"


def test_rejects_invalid_category():
    data = {
        "category": "random_issue",
        "priority": "high",
        "summary": "Customer has an issue.",
    }

    with pytest.raises(ValidationError):
        TriageOutput.model_validate(data)


def test_rejects_invalid_priority():
    data = {
        "category": "order_issue",
        "priority": "urgent",
        "summary": "Customer has an issue.",
    }

    with pytest.raises(ValidationError):
        TriageOutput.model_validate(data)


def test_rejects_missing_field():
    data = {"category": "order_issue", "priority": "high"}

    with pytest.raises(ValidationError):
        TriageOutput.model_validate(data)


def test_rejects_extra_field():
    data = {
        "category": "order_issue",
        "priority": "high",
        "summary": "Customer has an issue.",
        "ticket_id": "12345",
    }

    with pytest.raises(ValidationError):
        TriageOutput.model_validate(data)


def test_rejects_empty_summary():
    data = {
        "category": "order_issue",
        "priority": "high",
        "summary": "",
    }

    with pytest.raises(ValidationError):
        TriageOutput.model_validate(data)
