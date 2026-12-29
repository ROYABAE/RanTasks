import socket
import threading


class server:
    def __init__(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_ip = "127.0.0.1"
        self.clients = {}

    def start(self):
        self.server_socket.bind((self.server_ip, 5000))
        self.server_socket.listen()
        print("Server is running")
        threading.Thread(target=self.server_chat, daemon=True).start()

        while True:
            client_socket, client_address = self.server_socket.accept()
            threading.Thread(target=self.handle_client, args=(client_socket,), daemon=True).start()

    def server_chat(self):
        while True:
            message = input("")
            self.broadcast(b"server: " + message.encode(), None)

    def handle_client(self, client_socket):
        name = client_socket.recv(1024).decode()
        self.clients[client_socket] = name
        print(name + " connected")

        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            print(name + ": " + data.decode())
            self.broadcast(name.encode() + b": " + data, client_socket)

        del self.clients[client_socket]
        client_socket.close()
        print(name + " disconnected")

    def broadcast(self, message, sender_socket):
        for other_socket in list(self.clients):
            if other_socket is not sender_socket:
                other_socket.send(message)

server().start()
