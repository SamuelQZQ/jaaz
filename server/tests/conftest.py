"""
Pytest configuration and fixtures for backend tests.
"""
import os
import sys
import pytest
from pathlib import Path

# Add the parent directory to sys.path to allow importing from server
server_dir = Path(__file__).parent.parent
if str(server_dir) not in sys.path:
    sys.path.insert(0, str(server_dir))

# Set test environment variables
os.environ["CONFIG_PATH"] = os.path.join(server_dir, "tests", "test_data", "test_config.toml")
os.environ["USER_DATA_DIR"] = os.path.join(server_dir, "tests", "test_data")


@pytest.fixture
def test_data_dir():
    """Provide the test data directory path."""
    test_dir = Path(__file__).parent / "test_data"
    test_dir.mkdir(exist_ok=True)
    return test_dir


@pytest.fixture
def clean_test_data(test_data_dir):
    """Clean up test data before and after tests."""
    # Setup: clean before test
    config_file = test_data_dir / "test_config.toml"
    if config_file.exists():
        config_file.unlink()
    
    yield test_data_dir
    
    # Teardown: clean after test
    if config_file.exists():
        config_file.unlink()
