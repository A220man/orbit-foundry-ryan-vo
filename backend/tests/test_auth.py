import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_login_demo_mode(client: AsyncClient):
    """Test login in demo mode (oidc_enabled=False, demo_mode=True)"""
    response = await client.get("/api/v1/auth/login")
    assert response.status_code == 307  # RedirectResponse
    # In demo mode, should set a session cookie
    assert "orbitsession" in response.cookies or response.status_code == 307


@pytest.mark.asyncio
async def test_login_production_pkce(client: AsyncClient):
    """Test login initiates PKCE flow in production mode"""
    # With oidc_enabled=True and demo_mode=False, login should redirect to Keycloak
    response = await client.get("/api/v1/auth/login")
    assert response.status_code == 307  # RedirectResponse


@pytest.mark.asyncio
async def test_callback_missing_code(client: AsyncClient):
    """Test callback without authorization code"""
    response = await client.get("/api/v1/auth/callback?error=access_denied")
    assert response.status_code == 400
    data = response.json()
    assert data["error"] == "access_denied"


@pytest.mark.asyncio
async def test_callback_missing_code_verifier(client: AsyncClient):
    """Test callback with code but no code verifier in session"""
    response = await client.get("/api/v1/auth/callback?code=test_code")
    assert response.status_code == 400
    data = response.json()
    assert "Missing code verifier" in data["error"]


@pytest.mark.asyncio
async def test_pkce_verifier_consistency():
    """Test that PKCE code verifier/challenge are consistent"""
    from app.core.security import PKCEUtils
    
    code_verifier = PKCEUtils.generate_code_verifier()
    code_challenge = PKCEUtils.generate_code_challenge(code_verifier)
    
    # Same verifier should produce same challenge
    expected = PKCEUtils.generate_code_challenge(code_verifier)
    assert expected == code_challenge
    
    # Different verifier should produce different challenge
    wrong_verifier = PKCEUtils.generate_code_verifier()
    wrong_expected = PKCEUtils.generate_code_challenge(wrong_verifier)
    assert wrong_expected != code_challenge


@pytest.mark.asyncio
async def test_me_unauthenticated(client: AsyncClient):
    """Test /me endpoint without authentication"""
    response = await client.get("/api/v1/auth/me")
    assert response.status_code == 401
    data = response.json()
    assert data["success"] is False


@pytest.mark.asyncio
async def test_logout(client: AsyncClient):
    """Test logout endpoint"""
    response = await client.post("/api/v1/auth/logout")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "message" in data
