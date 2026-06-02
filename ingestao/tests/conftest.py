import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user_autenticado(db):
    user = User.objects.create_user(
        username="testuser",
        password="testpass123",
        email="testuser@example.com",
    )
    client = APIClient()
    client.force_authenticate(user=user)
    return client
