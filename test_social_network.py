import pytest
from social_network import SocialNetwork


class TestSocialNetwork:
    def test_create_social_network(self):
        network = SocialNetwork()
        assert network.users == {}
