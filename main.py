from social_network import SocialNetwork


def main():
    network = SocialNetwork()
    current_user = None
    
    print("Мини-социальная сеть")
    
    while True:
        if current_user is None:
            print("\n1. Регистрация")
            print("2. Вход")
            print("3. Выход")
            choice = input("Выберите действие: ")
            
            if choice == "1":
                username = input("Введите имя пользователя: ")
                password = input("Введите пароль: ")
                user = network.register(username, password)
                if user:
                    print(f"Пользователь {username} успешно зарегистрирован!")
                else:
                    print("Ошибка: пользователь с таким именем уже существует")
            
            elif choice == "2":
                username = input("Введите имя пользователя: ")
                password = input("Введите пароль: ")
                user = network.login(username, password)
                if user:
                    current_user = user
                    print(f"Добро пожаловать, {username}!")
                else:
                    print("Ошибка: неверное имя пользователя или пароль")
            
            elif choice == "3":
                print("До свидания!")
                break
        
        else:
            print(f"\nВы вошли как {current_user.username}")
            print("1. Добавить друга")
            print("2. Показать друзей")
            print("3. Отправить сообщение")
            print("4. Показать сообщения")
            print("5. Выйти из аккаунта")
            choice = input("Выберите действие: ")
            
            if choice == "1":
                friend_name = input("Введите имя пользователя для добавления в друзья: ")
                if friend_name in network.users:
                    friend = network.users[friend_name]
                    current_user.add_friend(friend)
                    print(f"{friend_name} добавлен в друзья!")
                else:
                    print("Ошибка: пользователь не найден")
            
            elif choice == "2":
                if current_user.friends:
                    print("Ваши друзья:")
                    for friend in current_user.friends:
                        print(f"- {friend.username}")
                else:
                    print("У вас пока нет друзей")
            
            elif choice == "3":
                friend_name = input("Введите имя друга: ")
                if friend_name in network.users:
                    friend = network.users[friend_name]
                    if friend in current_user.friends:
                        message = input("Введите сообщение: ")
                        current_user.send_message(friend, message)
                        print("Сообщение отправлено!")
                    else:
                        print("Ошибка: вы можете отправлять сообщения только друзьям")
                else:
                    print("Ошибка: пользователь не найден")
            
            elif choice == "4":
                if current_user.messages:
                    print("Ваши сообщения:")
                    for msg in current_user.messages:
                        print(f"От {msg['from']}: {msg['text']}")
                else:
                    print("У вас нет сообщений")
            
            elif choice == "5":
                current_user = None
                print("Вы вышли из аккаунта")


if __name__ == "__main__":
    main()
