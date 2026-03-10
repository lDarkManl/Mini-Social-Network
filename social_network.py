from user import User


class SocialNetwork:
    def __init__(self):
        self.users = {}
    
    def register(self, username, password):
        if username in self.users:
            return None
        user = User(username, password)
        self.users[username] = user
        return user
