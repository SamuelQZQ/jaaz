# Backend Unit Tests

This directory contains unit tests for the Jaaz backend server.

## Setup

Install test dependencies:

```bash
cd server
pip install -r requirements-test.txt
```

## Running Tests

Run all tests:

```bash
pytest
```

Run tests with verbose output:

```bash
pytest -v
```

Run specific test file:

```bash
pytest tests/test_config_service.py
```

Run tests with coverage report:

```bash
pytest --cov=services --cov=routers --cov-report=html
```

Run only specific test class or method:

```bash
pytest tests/test_config_service.py::TestConfigService::test_initialize_creates_default_config
```

## Test Structure

- `conftest.py` - Pytest configuration and shared fixtures
- `test_config_service.py` - Tests for config service
- `test_config_router.py` - Tests for config router endpoints
- `test_data/` - Test data directory (automatically created)

## Writing Tests

Tests use:
- **pytest** - Testing framework
- **pytest-asyncio** - Async test support
- **httpx** - Async HTTP client for testing FastAPI endpoints
- **pytest-cov** - Coverage reporting

### Example Test

```python
import pytest

@pytest.mark.asyncio
async def test_example(clean_test_data):
    """Test description."""
    # Arrange
    config_service = ConfigService()
    
    # Act
    await config_service.initialize()
    
    # Assert
    assert config_service.initialized is True
```

## Coverage

After running tests with coverage, open the HTML report:

```bash
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
```

## Notes

- Tests use isolated test data directory to avoid affecting production data
- All test fixtures automatically clean up after execution
- Async tests are marked with `@pytest.mark.asyncio`
