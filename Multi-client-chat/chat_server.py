import socket
import threading

# מילון של כל המחוברים: הסוקט של הלקוח -> השם שלו
clients = {}


# שולחת את ההודעה לכולם, חוץ ממי ששלח אותה
def broadcast(message, sender):
    for client in list(clients):
        if client != sender:
            try:
                client.send(message.encode())
            except OSError:
                pass  # הלקוח הזה בדיוק התנתק, ממשיכים לבא אחריו


def handle_client(client):
    # ההודעה הראשונה שכל לקוח שולח היא השם שלו
    name = client.recv(1024).decode()
    clients[client] = name
    print(name + " connected")
    try:
        while True:
            message = client.recv(1024).decode()
            # הודעה ריקה אומרת שהלקוח התנתק
            if message == "":
                break
            print(name + ": " + message)
            broadcast(name + ": " + message, client)
    except ConnectionError:
        pass  # הלקוח נסגר בפתאומיות
    del clients[client]
    client.close()
    print(name + " disconnected")


# מאפשרת גם למי שמפעיל את השרת לכתוב הודעות
def server_chat():
    while True:
        broadcast("server: " + input(), None)


server = socket.socket()
server.bind(("127.0.0.1", 5000))
server.listen()
print("Server is running")
threading.Thread(target=server_chat, daemon=True).start()

while True:
    new_client, address = server.accept()
    threading.Thread(target=handle_client, args=(new_client,), daemon=True).start()
