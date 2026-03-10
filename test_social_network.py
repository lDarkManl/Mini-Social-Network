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
