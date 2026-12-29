import os
import random
import socket
import time
import winreg

# פותחים את המפתח ב-registry. אם הוא לא קיים, הוא נוצר.
registryKey = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\CyberIsGood\Client")

# קוראים את כל הערכים השמורים לתוך מילון: שם -> ערך
registryValues = {}
for valueIndex in range(winreg.QueryInfoKey(registryKey)[1]):
    valueName, valueData, valueType = winreg.EnumValue(registryKey, valueIndex)
    registryValues[valueName] = valueData

if "server_ip" in registryValues:
    # כבר הרצנו פעם, אז הכתובת שמורה
    serverIp = registryValues["server_ip"]
    serverPort = registryValues["server_port"]
else:
    # הרצה ראשונה: שואלים את המשתמש ושומרים
    # REG_SZ = טקסט, REG_DWORD = מספר
    serverIp = input("Server IP: ")
    serverPort = int(input("Server PORT: "))
    winreg.SetValueEx(registryKey, "server_ip", 0, winreg.REG_SZ, serverIp)
    winreg.SetValueEx(registryKey, "server_port", 0, winreg.REG_DWORD, serverPort)

# המספר של קובץ ה-tmp הבא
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

    # "a" = להוסיף לסוף הקובץ בלי למחוק את מה שיש בו
    with open("numbers.log", "a") as logFile:
        logFile.write(time.ctime() + " " + str(drawnNumber) + "\n")

    clientSocket.send(str(drawnNumber).encode())
    serverResponse = clientSocket.recv(1024).decode()
    print("Server calls count:", serverResponse)

    # 3600 שניות = שעה. פעם בשעה יוצרים קובץ tmp חדש.
    if time.time() - lastFileTime >= 3600:
        with open("temp/" + str(fileIndex) + ".tmp", "w") as tempFile:
            for number in drawnNumbers:
                tempFile.write(str(number) + "\n")
        # שומרים את המספר הבא, כדי שנמשיך ממנו גם בהרצה הבאה
        fileIndex += 1
        winreg.SetValueEx(registryKey, "file_index", 0, winreg.REG_DWORD, fileIndex)
        lastFileTime = time.time()

    time.sleep(10)
