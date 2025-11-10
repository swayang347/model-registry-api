import pytest
from pathlib import Path
from app.config import Config

def test_app_version():
    """Test that app_version property works"""
    config = Config()
    # TODO: Assert that config.app_version equals "0.1.0"
    assert config.app_version == "0.1.0"
    pass