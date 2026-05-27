import pytest

from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask application."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestHelloWorldEndpoint:
    """Tests for the 'Hello, world!' endpoint."""

    def test_get_returns_200(self, client):
        """GET / should return a 200 status code."""
        response = client.get("/")
        assert response.status_code == 200

    def test_get_returns_hello_world_message(self, client):
        """GET / should return a JSON body with 'Hello, world!' message."""
        response = client.get("/")
        data = response.get_json()
        assert data == {"message": "Hello, world!"}

    def test_response_content_type_is_json(self, client):
        """GET / should return a response with JSON content type."""
        response = client.get("/")
        assert response.content_type == "application/json"

    def test_post_method_not_allowed(self, client):
        """POST / should return 405 Method Not Allowed."""
        response = client.post("/")
        assert response.status_code == 405

    def test_put_method_not_allowed(self, client):
        """PUT / should return 405 Method Not Allowed."""
        response = client.put("/")
        assert response.status_code == 405

    def test_delete_method_not_allowed(self, client):
        """DELETE / should return 405 Method Not Allowed."""
        response = client.delete("/")
        assert response.status_code == 405

    def test_patch_method_not_allowed(self, client):
        """PATCH / should return 405 Method Not Allowed."""
        response = client.patch("/")
        assert response.status_code == 405

    def test_nonexistent_route_returns_404(self, client):
        """GET /nonexistent should return 404 Not Found."""
        response = client.get("/nonexistent")
        assert response.status_code == 404

    def test_response_message_key_exists(self, client):
        """Response JSON should contain a 'message' key."""
        response = client.get("/")
        data = response.get_json()
        assert "message" in data

    def test_response_message_is_string(self, client):
        """The 'message' value should be a string."""
        response = client.get("/")
        data = response.get_json()
        assert isinstance(data["message"], str)
