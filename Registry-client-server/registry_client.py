import os
import random
import socket
import time
import winreg

registryKey = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\CyberIsGood\Client")

registryValues = {}
for valueIndex in range(winreg.QueryInfoKey(registryKey)[1]):
    valueName, valueData, valueType = winreg.EnumValue(registryKey, valueIndex)
    registryValues[valueName] = valueData

if "server_ip" in registryValues:
    serverIp = registryValues["server_ip"]
    serverPort = registryValues["server_port"]
else:
    serverIp = input("Server IP: ")
    serverPort = int(input("Server PORT: "))
    winreg.SetValueEx(registryKey, "server_ip", 0, winreg.REG_SZ, serverIp)
    winreg.SetValueEx(registryKey, "server_port", 0, winreg.REG_DWORD, serverPort)

if "file_index" in registryValues:
    fileIndex = registryValues["file_index"]
else:
    fileIndex = 1

os.makedirs("temp", exist_ok=True)

clientSocket = socket.socket()
clientSocket.connect((serverIp, serverPort))

drawnNumbers = []
lastFileTime = time.time()

while True:
    drawnNumber = random.randint(1, 10000)
    drawnNumbers.append(drawnNumber)

    with open("numbers.log", "a") as logFile:
        logFile.write(time.ctime() + " " + str(drawnNumber) + "\n")

    clientSocket.send(str(drawnNumber).encode())
    serverResponse = clientSocket.recv(1024).decode()
    print("Server calls count:", serverResponse)

    if time.time() - lastFileTime >= 3600:
        with open("temp/" + str(fileIndex) + ".tmp", "w") as tempFile:
            tempFile.write("\n".join(str(number) for number in drawnNumbers))
        fileIndex += 1
        winreg.SetValueEx(registryKey, "file_index", 0, winreg.REG_DWORD, fileIndex)
        lastFileTime = time.time()

    time.sleep(10)
