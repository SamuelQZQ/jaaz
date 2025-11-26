"""
Unit tests for data models.
"""
import pytest
from pydantic import ValidationError
from models.config_model import LLMConfig, ConfigUpdate, ModelInfo


class TestLLMConfig:
    """Test cases for LLMConfig model."""

    def test_llm_config_valid_creation(self):
        """Test creating a valid LLMConfig."""
        config = LLMConfig(
            model="gpt-4o",
            base_url="https://api.openai.com/v1/",
            api_key="test-key",
            max_tokens=8192,
            temperature=0.7
        )
        
        assert config.model == "gpt-4o"
        assert config.base_url == "https://api.openai.com/v1/"
        assert config.api_key == "test-key"
        assert config.max_tokens == 8192
        assert config.temperature == 0.7

    def test_llm_config_missing_required_field(self):
        """Test that LLMConfig requires all fields."""
        with pytest.raises(ValidationError):
            LLMConfig(
                model="gpt-4o",
                base_url="https://api.openai.com/v1/",
                # Missing api_key, max_tokens, temperature
            )

    def test_llm_config_type_validation(self):
        """Test that LLMConfig validates field types."""
        with pytest.raises(ValidationError):
            LLMConfig(
                model="gpt-4o",
                base_url="https://api.openai.com/v1/",
                api_key="test-key",
                max_tokens="invalid",  # Should be int
                temperature=0.7
            )

    def test_llm_config_temperature_bounds(self):
        """Test LLMConfig with different temperature values."""
        # Valid temperatures
        for temp in [0.0, 0.5, 1.0, 2.0]:
            config = LLMConfig(
                model="gpt-4o",
                base_url="https://api.openai.com/v1/",
                api_key="test-key",
                max_tokens=8192,
                temperature=temp
            )
            assert config.temperature == temp


class TestConfigUpdate:
    """Test cases for ConfigUpdate model."""

    def test_config_update_valid_creation(self):
        """Test creating a valid ConfigUpdate."""
        llm_config = LLMConfig(
            model="gpt-4o",
            base_url="https://api.openai.com/v1/",
            api_key="test-key",
            max_tokens=8192,
            temperature=0.7
        )
        
        config_update = ConfigUpdate(llm=llm_config)
        
        assert config_update.llm.model == "gpt-4o"
        assert config_update.llm.api_key == "test-key"

    def test_config_update_nested_validation(self):
        """Test that ConfigUpdate validates nested LLMConfig."""
        with pytest.raises(ValidationError):
            ConfigUpdate(llm={
                "model": "gpt-4o",
                "base_url": "https://api.openai.com/v1/",
                # Missing required fields
            })


class TestModelInfo:
    """Test cases for ModelInfo TypedDict."""

    def test_model_info_text_type(self):
        """Test creating ModelInfo with text type."""
        model_info: ModelInfo = {
            'provider': 'openai',
            'model': 'gpt-4o',
            'url': 'https://api.openai.com/v1/',
            'type': 'text'
        }
        
        assert model_info['provider'] == 'openai'
        assert model_info['type'] == 'text'

    def test_model_info_image_type(self):
        """Test creating ModelInfo with image type."""
        model_info: ModelInfo = {
            'provider': 'comfyui',
            'model': 'sdxl-model',
            'url': 'http://127.0.0.1:8188',
            'type': 'image'
        }
        
        assert model_info['provider'] == 'comfyui'
        assert model_info['type'] == 'image'

    def test_model_info_tool_type(self):
        """Test creating ModelInfo with tool type."""
        model_info: ModelInfo = {
            'provider': 'system',
            'model': 'calculator',
            'url': '',
            'type': 'tool'
        }
        
        assert model_info['provider'] == 'system'
        assert model_info['type'] == 'tool'

    def test_model_info_video_type(self):
        """Test creating ModelInfo with video type."""
        model_info: ModelInfo = {
            'provider': 'custom',
            'model': 'video-gen',
            'url': 'http://localhost:8000',
            'type': 'video'
        }
        
        assert model_info['type'] == 'video'

    def test_model_info_all_fields_present(self):
        """Test that ModelInfo contains all expected fields."""
        model_info: ModelInfo = {
            'provider': 'openai',
            'model': 'gpt-4o',
            'url': 'https://api.openai.com/v1/',
            'type': 'text'
        }
        
        required_keys = ['provider', 'model', 'url', 'type']
        for key in required_keys:
            assert key in model_info
