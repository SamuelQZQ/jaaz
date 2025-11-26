"""
Unit tests for config_service.
"""
import os
import pytest
import toml
from pathlib import Path
from services.config_service import ConfigService, DEFAULT_PROVIDERS_CONFIG


@pytest.mark.asyncio
class TestConfigService:
    """Test cases for ConfigService class."""

    async def test_initialize_creates_default_config(self, clean_test_data):
        """Test that initialize creates a default config file when none exists."""
        config_service = ConfigService()
        
        # Ensure config doesn't exist
        assert not config_service.exists_config()
        
        # Initialize service
        await config_service.initialize()
        
        # Verify config file was created
        assert config_service.exists_config()
        assert config_service.initialized is True
        
        # Verify default config content
        assert 'jaaz' in config_service.app_config
        assert 'openai' in config_service.app_config
        assert 'ollama' in config_service.app_config

    async def test_get_config_returns_valid_config(self, clean_test_data):
        """Test that get_config returns the current configuration."""
        config_service = ConfigService()
        await config_service.initialize()
        
        config = config_service.get_config()
        
        # Verify config structure
        assert isinstance(config, dict)
        assert 'jaaz' in config
        assert 'url' in config['jaaz']
        assert 'models' in config['jaaz']

    async def test_update_config_saves_successfully(self, clean_test_data):
        """Test that update_config saves configuration changes."""
        config_service = ConfigService()
        await config_service.initialize()
        
        # Create updated config
        updated_config = config_service.get_config().copy()
        updated_config['openai']['api_key'] = 'test-api-key-12345'
        
        # Update config
        result = await config_service.update_config(updated_config)
        
        # Verify update was successful
        assert result['status'] == 'success'
        assert config_service.app_config['openai']['api_key'] == 'test-api-key-12345'
        
        # Verify config was persisted to file
        with open(config_service.config_file, 'r') as f:
            saved_config = toml.load(f)
        assert saved_config['openai']['api_key'] == 'test-api-key-12345'

    async def test_jaaz_url_always_uses_env_variable(self, clean_test_data):
        """Test that jaaz URL is always set from environment variable."""
        # Set a custom BASE_API_URL
        os.environ['BASE_API_URL'] = 'https://custom.jaaz.app'
        
        config_service = ConfigService()
        await config_service.initialize()
        
        config = config_service.get_config()
        
        # Verify jaaz URL is from environment
        assert config['jaaz']['url'] == 'https://custom.jaaz.app/api/v1/'
        
        # Clean up
        if 'BASE_API_URL' in os.environ:
            del os.environ['BASE_API_URL']

    async def test_exists_config_returns_correct_status(self, clean_test_data):
        """Test that exists_config correctly reports config file existence."""
        config_service = ConfigService()
        
        # Config should not exist initially
        assert config_service.exists_config() is False
        
        # Initialize to create config
        await config_service.initialize()
        
        # Config should now exist
        assert config_service.exists_config() is True

    async def test_custom_provider_is_marked(self, clean_test_data):
        """Test that custom providers are marked with is_custom flag."""
        config_service = ConfigService()
        
        # Create a config with custom provider
        config_file = Path(config_service.config_file)
        config_file.parent.mkdir(parents=True, exist_ok=True)
        
        custom_config = {
            'custom_provider': {
                'url': 'https://custom.api.com',
                'api_key': 'custom-key',
                'models': {
                    'custom-model': {'type': 'text'}
                }
            }
        }
        
        with open(config_file, 'w') as f:
            toml.dump(custom_config, f)
        
        # Initialize and verify custom flag
        await config_service.initialize()
        
        assert 'custom_provider' in config_service.app_config
        assert config_service.app_config['custom_provider'].get('is_custom') is True

    async def test_custom_model_is_marked(self, clean_test_data):
        """Test that custom models are marked with is_custom flag."""
        config_service = ConfigService()
        
        # Create a config with custom model in known provider
        config_file = Path(config_service.config_file)
        config_file.parent.mkdir(parents=True, exist_ok=True)
        
        custom_config = {
            'openai': {
                'url': 'https://api.openai.com/v1/',
                'api_key': 'test-key',
                'models': {
                    'gpt-4o': {'type': 'text'},
                    'custom-text-model': {'type': 'text'}
                }
            }
        }
        
        with open(config_file, 'w') as f:
            toml.dump(custom_config, f)
        
        # Initialize and verify custom flag
        await config_service.initialize()
        
        models = config_service.app_config['openai']['models']
        assert models['custom-text-model'].get('is_custom') is True
        assert models['gpt-4o'].get('is_custom') is None
