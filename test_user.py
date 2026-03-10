import pytest
from user import User


class TestUser:
    def test_create_user_has_username(self):
        user = User("ivan", "password123")
        assert user.username == "ivan"
    
    def test_create_user_has_password(self):
        user = User("ivan", "password123")
        assert user.password == "password123"
