import socket
import threading

server = socket.socket()
server.connect(("127.0.0.1", 5000))

name = input("name please:")
print("Hi " + name)
server.send(name.encode())


def send_messages():
    while True:
        server.send(input().encode())


# הכתיבה רצה ב-thread משלה, כדי שאפשר יהיה לכתוב ולקבל הודעות באותו זמן
threading.Thread(target=send_messages, daemon=True).start()

while True:
    message = server.recv(1024).decode()
    if message == "":
        break
    print(message)
