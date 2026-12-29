import socket
import winreg

# פותחים את המפתח ב-registry. אם הוא לא קיים, הוא נוצר.
registryKey = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\CyberIsGood\Server\Ips")

serverSocket = socket.socket()
serverSocket.bind(("0.0.0.0", 5000))
serverSocket.listen()
print("Server is listening...")

while True:
    clientSocket, clientAddress = serverSocket.accept()
    clientIp = clientAddress[0]
    try:
        while True:
            message = clientSocket.recv(1024).decode()
            # הודעה ריקה אומרת שהלקוח התנתק
            if message == "":
                break
            print(message)

            # לקוח מוכר: מוסיפים 1. לקוח חדש: מתחילים מ-1.
            try:
                callCount = winreg.QueryValueEx(registryKey, clientIp)[0] + 1
            except FileNotFoundError:
                callCount = 1
            winreg.SetValueEx(registryKey, clientIp, 0, winreg.REG_DWORD, callCount)
            clientSocket.send(str(callCount).encode())
    except ConnectionError:
        print("Client closed suddenly")
    clientSocket.close()
