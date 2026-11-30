class MessageSender:
    def send(self, message):
        print(f"Отправка: {message}")


class LoggingSender:
    def __init__(self, sender):
        self.sender = sender

    def send(self, message):
        print("Логирование отправки")
        self.sender.send(message)


class RetrySender:
    def __init__(self, sender, count=1):
        self.sender = sender
        self.count = count

    def send(self, message):
        print("Несколько раз")
        for _ in range(self.count):
            self.sender.send(message)

sender = MessageSender()

# sender = LoggingSender(sender)
sender = LoggingSender(sender)
sender = RetrySender(sender, count=3)

sender.send("Привет!")
