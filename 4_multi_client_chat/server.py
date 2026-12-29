import socket
import threading


class server:
    def __init__(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_ip = "127.0.0.1"
        # מילון של כל המחוברים: הסוקט של הלקוח -> השם שלו
        self.clients = {}

    def start(self):
        self.server_socket.bind((self.server_ip, 5000))
        self.server_socket.listen()
        print("Server is running")
        threading.Thread(target=self.server_chat, daemon=True).start()

        while True:
            # accept מחכה עד שלקוח חדש מתחבר
            client_socket, client_address = self.server_socket.accept()
            # לכל לקוח יש thread משלו, כדי שהשרת יוכל להקשיב לכולם יחד
            threading.Thread(target=self.handle_client, args=(client_socket,), daemon=True).start()

    # מאפשרת גם למי שמפעיל את השרת לכתוב הודעות
    def server_chat(self):
        while True:
            message = input("")
            self.broadcast(b"server: " + message.encode(), None)

    def handle_client(self, client_socket):
        # ההודעה הראשונה שכל לקוח שולח היא השם שלו
        name = client_socket.recv(1024).decode()
        self.clients[client_socket] = name
        print(name + " connected")

        while True:
            try:
                data = client_socket.recv(1024)
            except ConnectionError:
                # הלקוח נסגר בפתאומיות (למשל סגרו את החלון)
                break
            # הודעה ריקה אומרת שהלקוח התנתק
            if not data:
                break
            print(name + ": " + data.decode())
            self.broadcast(name.encode() + b": " + data, client_socket)

        del self.clients[client_socket]
        client_socket.close()
        print(name + " disconnected")

    # שולחת את ההודעה לכולם, חוץ ממי ששלח אותה
    def broadcast(self, message, sender_socket):
        for other_socket in list(self.clients):
            if other_socket is not sender_socket:
                try:
                    other_socket.send(message)
                except OSError:
                    # הלקוח הזה בדיוק התנתק, אז ממשיכים לבא אחריו
                    pass


server().start()
