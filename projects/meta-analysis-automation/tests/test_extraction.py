"""Tests for the extraction module.

Most logic is LLM-dependent and slow/expensive to test. Focus tests on:
    - Schema validation (StudyExtraction accepts valid input, rejects invalid)
    - Response parsing (parse_extraction handles malformed LLM output)
    - PDF text extraction on a known fixture
"""

import pytest

from src.extraction import StudyExtraction


def test_schema_accepts_minimal_input():
    """StudyExtraction should accept a study with only the required title."""
    study = StudyExtraction(title="Test Study")
    assert study.title == "Test Study"
    assert study.year is None


def test_schema_accepts_full_input():
    """All fields should be settable."""
    study = StudyExtraction(
        title="Test Study",
        year=2024,
        design_type="RCT",
        sample_size_treatment=100,
        effect_size=0.3,
        effect_size_type="Cohen's d",
    )
    assert study.effect_size == 0.3


def test_schema_rejects_invalid_types():
    """Pydantic should reject a string where an int is expected."""
    with pytest.raises(Exception):
        StudyExtraction(title="Test", sample_size_treatment="not-a-number")


# TODO: add tests for pdf_to_text once implemented
# TODO: add tests for parse_extraction with mocked LLM responses
