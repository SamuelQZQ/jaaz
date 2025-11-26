"""
Unit tests for config_router endpoints.
"""
import pytest
from httpx import AsyncClient
from fastapi import FastAPI
from routers import config_router
from services.config_service import ConfigService
from services.tool_service import tool_service


# Create a test app
@pytest.fixture
def test_app():
    """Create a test FastAPI app."""
    app = FastAPI()
    app.include_router(config_router.router)
    return app


@pytest.fixture
async def test_config_service(clean_test_data):
    """Create and initialize a test config service."""
    config_service = ConfigService()
    await config_service.initialize()
    return config_service


@pytest.mark.asyncio
class TestConfigRouter:
    """Test cases for config router endpoints."""

    async def test_config_exists_endpoint(self, test_app, test_config_service, monkeypatch):
        """Test GET /api/config/exists endpoint."""
        # Mock the config_service in the router module
        monkeypatch.setattr('routers.config_router.config_service', test_config_service)
        
        async with AsyncClient(app=test_app, base_url="http://test") as client:
            response = await client.get("/api/config/exists")
        
        assert response.status_code == 200
        data = response.json()
        assert 'exists' in data
        assert isinstance(data['exists'], bool)

    async def test_get_config_endpoint(self, test_app, test_config_service, monkeypatch):
        """Test GET /api/config endpoint."""
        # Mock the config_service in the router module
        monkeypatch.setattr('routers.config_router.config_service', test_config_service)
        
        async with AsyncClient(app=test_app, base_url="http://test") as client:
            response = await client.get("/api/config")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert 'jaaz' in data
        assert 'openai' in data

    async def test_update_config_endpoint(self, test_app, test_config_service, monkeypatch):
        """Test POST /api/config endpoint."""
        # Mock the services
        monkeypatch.setattr('routers.config_router.config_service', test_config_service)
        
        # Mock tool_service.initialize to avoid actual initialization
        async def mock_initialize():
            pass
        monkeypatch.setattr('routers.config_router.tool_service.initialize', mock_initialize)
        
        # Prepare update data
        update_data = test_config_service.get_config().copy()
        update_data['openai']['api_key'] = 'new-test-key'
        
        async with AsyncClient(app=test_app, base_url="http://test") as client:
            response = await client.post("/api/config", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'success'
        
        # Verify the config was actually updated
        assert test_config_service.app_config['openai']['api_key'] == 'new-test-key'
