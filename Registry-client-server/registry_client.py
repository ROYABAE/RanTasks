import os
import random
import socket
import time
import winreg

registryKey = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\CyberIsGood\Client")
try:
    # כבר הרצנו פעם: קוראים את מה ששמרנו
    serverIp = winreg.QueryValueEx(registryKey, "server_ip")[0]
    serverPort = winreg.QueryValueEx(registryKey, "server_port")[0]
    fileIndex = winreg.QueryValueEx(registryKey, "file_index")[0]
except FileNotFoundError:
    # הרצה ראשונה: שואלים את המשתמש ושומרים
    serverIp = input("Server IP: ")
    serverPort = int(input("Server PORT: "))
    fileIndex = 1
    winreg.SetValueEx(registryKey, "server_ip", 0, winreg.REG_SZ, serverIp)
    winreg.SetValueEx(registryKey, "server_port", 0, winreg.REG_DWORD, serverPort)
    winreg.SetValueEx(registryKey, "file_index", 0, winreg.REG_DWORD, fileIndex)

clientSocket = socket.socket()
clientSocket.connect((serverIp, serverPort))
os.makedirs("temp", exist_ok=True)
allNumbers = ""
lastFileTime = time.time()

while True:
    number = str(random.randint(1, 10000))
    allNumbers += number + "\n"
    with open("numbers.log", "a") as logFile:
        logFile.write(time.ctime() + " " + number + "\n")

    clientSocket.send(number.encode())
    print("Server calls count:", clientSocket.recv(1024).decode())

    # 3600 שניות = שעה. פעם בשעה יוצרים קובץ tmp חדש.
    if time.time() - lastFileTime >= 3600:
        with open("temp/" + str(fileIndex) + ".tmp", "w") as tempFile:
            tempFile.write(allNumbers)
        fileIndex += 1
        winreg.SetValueEx(registryKey, "file_index", 0, winreg.REG_DWORD, fileIndex)
        lastFileTime = time.time()

    time.sleep(10)
