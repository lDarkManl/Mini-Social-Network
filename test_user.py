import pytest
from user import User


class TestUser:
    def test_create_user_has_username(self):
        user = User("ivan", "password123")
        assert user.username == "ivan"
    
    def test_create_user_has_password(self):
        user = User("ivan", "password123")
        assert user.password == "password123"
    
    def test_user_has_empty_friends_list(self):
        user = User("ivan", "password123")
        assert user.friends == []
    
    def test_add_friend(self):
        user1 = User("ivan", "password123")
        user2 = User("maria", "password456")
        user1.add_friend(user2)
        assert user2 in user1.friends
    
    def test_user_has_empty_messages_list(self):
        user = User("ivan", "password123")
        assert user.messages == []
    
    def test_send_message_to_friend_returns_true(self):
        user1 = User("ivan", "password123")
        user2 = User("maria", "password456")
        user1.add_friend(user2)
        result = user1.send_message(user2, "Привет!")
        assert result == True
    
    def test_send_message_to_friend_adds_message(self):
        user1 = User("ivan", "password123")
        user2 = User("maria", "password456")
        user1.add_friend(user2)
        user1.send_message(user2, "Привет!")
        assert len(user2.messages) == 1
    
    def test_send_message_to_friend_correct_text(self):
        user1 = User("ivan", "password123")
        user2 = User("maria", "password456")
        user1.add_friend(user2)
        user1.send_message(user2, "Привет!")
        assert user2.messages[0]["text"] == "Привет!"
    
    def test_cannot_send_message_to_non_friend_returns_false(self):
        user1 = User("ivan", "password123")
        user2 = User("maria", "password456")
        result = user1.send_message(user2, "Привет!")
        assert result == False
    
    def test_cannot_send_message_to_non_friend_no_messages(self):
        user1 = User("ivan", "password123")
        user2 = User("maria", "password456")
        user1.send_message(user2, "Привет!")
        assert len(user2.messages) == 0
