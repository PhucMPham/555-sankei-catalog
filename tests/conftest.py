"""Pytest configuration and shared fixtures."""

import json
from pathlib import Path
from typing import Any

import pytest


@pytest.fixture
def project_root() -> Path:
    """Return project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def data_dir(project_root: Path) -> Path:
    """Return data directory path."""
    return project_root / "data"


@pytest.fixture
def sample_sankei_part() -> dict[str, Any]:
    """Sample Sankei 555 part data for testing."""
    return {
        "part_number": "SE-T401",
        "category": "TIE_ROD_END",
        "maker": "TOYOTA",
        "car_model": "COROLLA",
        "year_start": 2001,
        "year_end": None,
        "model_codes": ["ZZE120", "NZE121"],
        "position": "R/L",
    }


@pytest.fixture
def sample_toyodiy_part() -> dict[str, Any]:
    """Sample ToyoDIY OEM part data for testing."""
    return {
        "oem_number": "45046-19415",
        "description": "TIE ROD END SUB-ASSY, RH",
        "qty": 1,
        "position": "RH",
        "part_group": "4505",
    }


@pytest.fixture
def sample_cross_reference() -> dict[str, Any]:
    """Sample cross-reference mapping data for testing."""
    return {
        "45046-19415": {
            "555_parts": ["SE-T401"],
            "description": "TIE ROD END",
            "models": ["ZZE120", "NZE121"],
            "category": "TIE_ROD_END",
        }
    }


@pytest.fixture
def temp_json_file(tmp_path: Path) -> Path:
    """Create a temporary JSON file for testing."""
    file_path = tmp_path / "test_data.json"
    return file_path


def write_json(path: Path, data: Any) -> None:
    """Helper to write JSON file."""
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def read_json(path: Path) -> Any:
    """Helper to read JSON file."""
    with path.open(encoding="utf-8") as f:
        return json.load(f)
