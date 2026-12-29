import socket
import winreg

serverSocket = socket.socket()
serverSocket.bind(("0.0.0.0", 5000))
serverSocket.listen()
print("Server is listening...")

# פותחים את המפתח ב-registry. אם הוא לא קיים, הוא נוצר.
registryKey = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\CyberIsGood\Server\Ips")

while True:
    # מחכים שלקוח יתחבר
    clientConnection, clientAddress = serverSocket.accept()
    clientIp = clientAddress[0]

    while True:
        try:
            receivedData = clientConnection.recv(1024)
        except ConnectionError:
            # הלקוח נסגר בפתאומיות
            break
        # הודעה ריקה אומרת שהלקוח התנתק
        if not receivedData:
            break

        print(receivedData.decode())

        # קוראים את כל הערכים מה-registry לתוך מילון: IP -> מספר קריאות
        # QueryInfoKey(...)[1] = כמה ערכים יש במפתח
        registryValues = {}
        for valueIndex in range(winreg.QueryInfoKey(registryKey)[1]):
            valueName, valueData, valueType = winreg.EnumValue(registryKey, valueIndex)
            registryValues[valueName] = valueData

        # לקוח מוכר: מוסיפים 1. לקוח חדש: מתחילים מ-1.
        if clientIp in registryValues:
            callCount = registryValues[clientIp] + 1
        else:
            callCount = 1
        winreg.SetValueEx(registryKey, clientIp, 0, winreg.REG_DWORD, callCount)

        # מחזירים ללקוח כמה פעמים הוא קרא לשרת
        try:
            clientConnection.send(str(callCount).encode())
        except ConnectionError:
            # הלקוח נסגר לפני שהספקנו לענות לו
            break

    clientConnection.close()
