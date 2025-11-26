# Backend Testing - Quick Start Guide

## Installation

```bash
cd server
pip install -r requirements-test.txt
```

## Run Tests

```bash
# Quick run - all tests
pytest

# Or use the convenience script
./run_tests.sh

# Verbose output
pytest -v

# With coverage
pytest --cov=services --cov=routers --cov-report=term-missing
```

## Test Results

You should see output similar to:

```
collected 22 items

tests/test_config_service.py::TestConfigService::test_initialize_creates_default_config PASSED
tests/test_config_service.py::TestConfigService::test_get_config_returns_valid_config PASSED
tests/test_config_service.py::TestConfigService::test_update_config_saves_successfully PASSED
tests/test_config_service.py::TestConfigService::test_jaaz_url_always_uses_env_variable PASSED
tests/test_config_service.py::TestConfigService::test_exists_config_returns_correct_status PASSED
tests/test_config_service.py::TestConfigService::test_custom_provider_is_marked PASSED
tests/test_config_service.py::TestConfigService::test_custom_model_is_marked PASSED
tests/test_config_router.py::TestConfigRouter::test_config_exists_endpoint PASSED
tests/test_config_router.py::TestConfigRouter::test_get_config_endpoint PASSED
tests/test_config_router.py::TestConfigRouter::test_update_config_endpoint PASSED
tests/test_models.py::TestLLMConfig::test_llm_config_valid_creation PASSED
tests/test_models.py::TestLLMConfig::test_llm_config_missing_required_field PASSED
tests/test_models.py::TestLLMConfig::test_llm_config_type_validation PASSED
tests/test_models.py::TestLLMConfig::test_llm_config_temperature_bounds PASSED
tests/test_models.py::TestConfigUpdate::test_config_update_valid_creation PASSED
tests/test_models.py::TestConfigUpdate::test_config_update_nested_validation PASSED
tests/test_models.py::TestModelInfo::test_model_info_text_type PASSED
tests/test_models.py::TestModelInfo::test_model_info_image_type PASSED
tests/test_models.py::TestModelInfo::test_model_info_tool_type PASSED
tests/test_models.py::TestModelInfo::test_model_info_video_type PASSED
tests/test_models.py::TestModelInfo::test_model_info_all_fields_present PASSED

===================== 22 passed in 2.5s =====================
```

## What's Tested

✅ **ConfigService** - Configuration management and persistence  
✅ **ConfigRouter** - API endpoints for configuration  
✅ **Data Models** - Pydantic models validation  

## Test Coverage

- 22 unit tests covering core functionality
- Async test support for asynchronous operations
- Isolated test environment to prevent data pollution
- Automatic cleanup of test data

## Next Steps

For detailed documentation, see:
- `tests/README.md` - Complete testing guide
- `tests/TESTING_SUMMARY.md` - Detailed test coverage summary

To add more tests, follow the patterns in existing test files.
