from user import User


class SocialNetwork:
    def __init__(self):
        self.users = {}
    
    def register(self, username, password):
        user = User(username, password)
        self.users[username] = user
        return user
