import socket
import threading


class client:
    def __init__(self):
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_ip = "127.0.0.1"
        self.server_port = 5000

    # מחכה שהמשתמש יכתוב הודעה, ושולחת אותה לשרת
    def send_messages(self):
        while True:
            message = input("")
            self.client_socket.send(message.encode())

    # מחכה להודעות מהשרת, ומדפיסה אותן
    def receive_messages(self):
        while True:
            data = self.client_socket.recv(1024)
            if not data:
                break
            print(data.decode())

    def start(self):
        self.client_socket.connect((self.server_ip, self.server_port))

        name = input("name please:")
        print("Hi " + name)
        self.client_socket.send(name.encode())

        # שני threads, כדי שאפשר יהיה לכתוב ולקבל הודעות באותו זמן
        receive_thread = threading.Thread(target=self.receive_messages, daemon=True)
        send_thread = threading.Thread(target=self.send_messages, daemon=True)
        receive_thread.start()
        send_thread.start()
        # התוכנה ממשיכה לרוץ כל עוד יש חיבור לשרת
        receive_thread.join()


client().start()
