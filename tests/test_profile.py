import pytest
import uuid

from types import SimpleNamespace

from app.main import app
from app.security.dependencies import get_current_administrator


# Mock administrator
def overrid_current_administrator():
    return SimpleNamespace(
        id=1,
        username="test_admin",
        is_active=True
    )


# Authentication fixture
@pytest.fixture(autouse=True)
def authenticated_administrator():
    app.dependency_overrides[get_current_administrator] = overrid_current_administrator

    yield

    app.dependency_overrides.pop(get_current_administrator, None)


def test_create_profile(client):
    """Test create a new profile"""
    response = client.post(
        "/profile", 
        json={
            "username": "tester",
            "full_name": "testing testerton",
            "bio": "Like you wouldn't believe",
            "location": "123 What St. Birmingham, New York",
            "github_url": "https://github.com/example",
            "primary_language": ["Python"],
            "secondary_language": ["JavaScript"],
            "current_focus": "Getting a better job",
            "learning_path": "Learning by doing",
            "projects_count": 3    
        }
    )

    # Assertions
    assert response.status_code == 201
    assert response.json()["username"] == "tester"
    assert response.json()["full_name"] == "testing testerton"
    assert response.json()["bio"] == "Like you wouldn't believe"
    assert response.json()["location"] == "123 What St. Birmingham, New York"
    assert response.json()["github_url"] == "https://github.com/example"
    assert response.json()["primary_language"] == ["Python"]
    assert response.json()["secondary_language"] == ["JavaScript"]
    assert response.json()["current_focus"] == "Getting a better job"
    assert response.json()["learning_path"] == "Learning by doing"
    assert response.json()["projects_count"] == 3


def test_profile_creation_duplication(client):
    """Test duplication handling"""
    payload = {
        "username": "Bester",
        "full_name": "testing testerton",
        "bio": "Like you wouldn't believe",
        "location": "123 What St. Birmingham, New York",
        "github_url": "https://github.com/example",
        "primary_language": ["Python"],
        "secondary_language": ["JavaScript"],
        "current_focus": "Getting a better job",
        "learning_path": "Learning by doing",
        "projects_count": 3   
    }

    # First create succeeds
    first_response = client.post(
        "/profile",
        json=payload
    )

    # Assertion
    assert first_response.status_code == 201

    # Second create fails
    response = client.post(
        "/profile",
        json=payload
    )

    # Assertion
    assert response.status_code == 409


@pytest.fixture
def created_profile(client):
    """Fixture to create a project for testing"""
    response = client.post(
        "/profile",
        json={
            "username": f"user_{uuid.uuid4().hex[:8]}",
            "full_name": "testing testerton",
            "bio": "Like you wouldn't believe",
            "location": "123 What St. Birmingham, New York",
            "github_url": "https://github.com/example",
            "primary_language": ["Python"],
            "secondary_language": ["JavaScript"],
            "current_focus": "Getting a better job",
            "learning_path": "Learning by doing",
            "projects_count": 3 

        }
    )

    assert response.status_code == 201, response.json()
    return response.json()


def test_get_profile(client, created_profile):
    """Create profile and test retrieval"""
    profile_test = created_profile["username"]

    # Retrieve profile
    response = client.get(
        f"/profile/{profile_test}"
    )

    # Assertions
    assert response.status_code == 200
    assert response.json()["username"] == profile_test


def test_get_profile_not_found(client):
    """Test get with non-existent profile"""
    response = client.get(
        "/profile/989"
    )

    # Assertion
    assert response.status_code == 404


def test_update_profile(client, created_profile):
    """Create a profile and test update"""
    profile_test = created_profile["username"]

    response = client.put(
        f"/profile/{profile_test}",
        json={
            "full_name": "Bestie testing testerton"
        }
    )

    # Assertions
    assert response.status_code == 200
    assert response.json()["username"] == profile_test
    assert response.json()["full_name"] == "Bestie testing testerton"
    

def test_update_profile_not_found(client):
    """Test update with non-existent profile"""
    response = client.put(
        "/profile/999",
        json={
            "username": "Haddy"
        }
    )

    # Assertion
    assert response.status_code == 404


def test_update_profile_invalid_data(client, created_profile):
    """Test update profile with invalid data"""
    profile_test = created_profile["username"]

    response = client.put(
        f"/profile/{profile_test}",
        json={
            "username": ""
        }
    )

    assert response.status_code == 422



def test_update_profile_duplicate_username(client):
    """Attempt to rename a profile to an existing name"""

    # Create first profile
    client.post(
        "/profile",
        json={
            "username": "User One",
            "full_name": "testing testerton",
            "bio": "Like you wouldn't believe",
            "location": "123 What St. Birmingham, New York",
            "github_url": "https://github.com/example",
            "primary_language": ["Python"],
            "secondary_language": ["JavaScript"],
            "current_focus": "Getting a better job",
            "learning_path": "Learning by doing",
            "projects_count": 3    
        }
    )

    # Create second profile
    client.post(
        "/profile",
        json={
            "username": "Second User",
            "full_name": "testing testerton",
            "bio": "Like you wouldn't believe",
            "location": "123 What St. Birmingham, New York",
            "github_url": "https://github.com/example",
            "primary_language": ["Python"],
            "secondary_language": ["JavaScript"],
            "current_focus": "Getting a better job",
            "learning_path": "Learning by doing",
            "projects_count": 3 
        }
    )

    # Test
    response = client.put(
        "/profile/User One",
        json={
            "username": "Second User"
        }
    )

    # Assertion
    assert response.status_code == 409


def test_delete_profile(client, created_profile):
    """Create a profile and test delete"""
    profile_test = created_profile["username"]

    response = client.delete(
        f"/profile/{profile_test}"
    )

    # Assertions
    assert response.status_code == 200


def test_delete_profile_not_found(client):
    """Test delete with non-existent profile"""
    response = client.delete(
        "/profile/999"
    )

    # Assertion
    assert response.status_code == 404

