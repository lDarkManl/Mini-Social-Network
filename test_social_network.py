import pytest
from social_network import SocialNetwork


class TestSocialNetwork:
    def test_create_social_network(self):
        network = SocialNetwork()
        assert network.users == {}
    
    def test_register_user_returns_user(self):
        network = SocialNetwork()
        user = network.register("ivan", "password123")
        assert user.username == "ivan"
    
    def test_register_user_adds_to_network(self):
        network = SocialNetwork()
        network.register("ivan", "password123")
        assert "ivan" in network.users
    
    def test_cannot_register_duplicate_username(self):
        network = SocialNetwork()
        network.register("ivan", "password123")
        user2 = network.register("ivan", "password456")
        assert user2 is None
    
    def test_login_success_returns_user(self):
        network = SocialNetwork()
        network.register("ivan", "password123")
        user = network.login("ivan", "password123")
        assert user is not None
    
    def test_login_success_correct_username(self):
        network = SocialNetwork()
        network.register("ivan", "password123")
        user = network.login("ivan", "password123")
        assert user.username == "ivan"
    
    def test_login_wrong_password(self):
        network = SocialNetwork()
        network.register("ivan", "password123")
        user = network.login("ivan", "wrongpassword")
        assert user is None
    
    def test_login_nonexistent_user(self):
        network = SocialNetwork()
        user = network.login("ivan", "password123")
        assert user is None
