"""LLM-based extraction of study characteristics from research reports.

The extraction pipeline:
    1. Load a PDF and extract its text (pdf_to_text)
    2. Send the text + prompt to the LLM (call_llm)
    3. Parse the structured response (parse_extraction)
    4. Validate against the schema (StudyExtraction)
    5. Return a typed object

Day-one task: confirm the schema below with Instructure stakeholders and
Oluwaseun before any extraction runs. The schema drives everything downstream.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Schema
# ---------------------------------------------------------------------------
# Draft schema. REVIEW with Oluwaseun + Instructure before locking.
# Fields chosen to align with WWC/ESSA reporting conventions.


class StudyExtraction(BaseModel):
    """Structured representation of a single efficacy study."""

    # --- Metadata ---
    title: str
    authors: Optional[str] = None
    year: Optional[int] = None
    source_url: Optional[str] = None

    # --- Study design ---
    design_type: Optional[str] = Field(
        None,
        description="e.g., RCT, quasi-experimental, single-group pre/post",
    )
    randomization: Optional[str] = None
    comparison_group: Optional[str] = None

    # --- Population ---
    sample_size_treatment: Optional[int] = None
    sample_size_control: Optional[int] = None
    grade_level: Optional[str] = None
    setting: Optional[str] = Field(None, description="e.g., urban, rural, mixed")
    demographics_notes: Optional[str] = None

    # --- Intervention ---
    intervention_name: Optional[str] = None
    intervention_description: Optional[str] = None
    duration_weeks: Optional[float] = None
    dosage_notes: Optional[str] = None

    # --- Outcomes ---
    outcome_measure: Optional[str] = None
    outcome_domain: Optional[str] = Field(
        None,
        description="e.g., math, reading, ELA, science",
    )
    effect_size: Optional[float] = None
    effect_size_type: Optional[str] = Field(
        None,
        description="e.g., Cohen's d, Hedges' g, odds ratio",
    )
    standard_error: Optional[float] = None
    p_value: Optional[float] = None

    # --- Quality / ESSA ---
    essa_level: Optional[str] = Field(
        None,
        description="ESSA evidence tier: I, II, III, or IV",
    )
    risk_of_bias_notes: Optional[str] = None

    # --- Provenance ---
    extraction_confidence: Optional[float] = Field(
        None,
        description="LLM-reported confidence 0-1; for downstream filtering",
    )
    extraction_notes: Optional[str] = None


# ---------------------------------------------------------------------------
# Pipeline stubs
# ---------------------------------------------------------------------------


def pdf_to_text(pdf_path: Path) -> str:
    """Extract text from a PDF.

    TODO: implement with pymupdf for speed; fallback to pdfplumber for
    table-heavy reports. Decide on OCR strategy for scanned reports.
    """
    raise NotImplementedError("Implement during hackweek")


def load_prompt(prompt_path: Path) -> str:
    """Load a prompt template from a text file."""
    return prompt_path.read_text(encoding="utf-8")


def call_llm(prompt: str, document_text: str, model: Optional[str] = None) -> str:
    """Send the prompt + document to the LLM and return the raw response.

    TODO: implement with anthropic client. Decide on:
        - model (Sonnet vs Opus)
        - max_tokens
        - temperature (probably 0 for extraction)
        - prompt caching for the document text
    """
    raise NotImplementedError("Implement during hackweek")


def parse_extraction(llm_response: str) -> StudyExtraction:
    """Parse the LLM's structured response into a StudyExtraction object.

    TODO: decide on output format with team. Options:
        - JSON in fenced code block
        - XML tags (more reliable for Claude)
        - Tool use with structured outputs
    """
    raise NotImplementedError("Implement during hackweek")


def extract_study(pdf_path: Path, prompt_path: Path) -> StudyExtraction:
    """End-to-end extraction for a single report."""
    document_text = pdf_to_text(pdf_path)
    prompt = load_prompt(prompt_path)
    response = call_llm(prompt, document_text)
    return parse_extraction(response)


if __name__ == "__main__":
    # Smoke test
    print(f"Schema fields: {list(StudyExtraction.model_fields.keys())}")
    print(f"Total fields: {len(StudyExtraction.model_fields)}")
