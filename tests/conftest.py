"""Test configuration and fixtures."""

import tempfile
from collections.abc import Generator
from pathlib import Path

import numpy as np
import pytest


@pytest.fixture
def temp_video_path() -> Generator[Path, None, None]:
    """Create a temporary video file path for testing."""
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
        yield Path(f.name)
    Path(f.name).unlink(missing_ok=True)


@pytest.fixture
def sample_detection() -> dict[str, float | int | list[int]]:
    """Sample detection data for testing."""
    return {
        "bbox": [100, 100, 200, 200],
        "confidence": 0.85,
        "class_id": 0,  # player
        "timestamp": 10.5,
    }


@pytest.fixture
def sample_frame() -> np.ndarray[np.uint8, np.dtype[np.uint8]]:
    """Generate a sample video frame for testing."""
    return np.random.randint(0, 255, (720, 1280, 3), dtype=np.uint8)
