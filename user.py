class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.friends = []
        self.messages = []
    
    def add_friend(self, user):
        if user not in self.friends:
            self.friends.append(user)
    
    def send_message(self, recipient, text):
        if recipient in self.friends:
            return True
        return False
