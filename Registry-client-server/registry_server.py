import socket
import winreg

serverSocket = socket.socket()
serverSocket.bind(("0.0.0.0", 5000))
serverSocket.listen()
print("Server is listening...")

registryKey = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\CyberIsGood\Server\Ips")

while True:
    clientConnection, clientAddress = serverSocket.accept()
    clientIp = clientAddress[0]

    while True:
        receivedData = clientConnection.recv(1024)
        if not receivedData:
            break

        print(receivedData.decode())

        registryValues = {}
        for valueIndex in range(winreg.QueryInfoKey(registryKey)[1]):
            valueName, valueData, valueType = winreg.EnumValue(registryKey, valueIndex)
            registryValues[valueName] = valueData

        if clientIp in registryValues:
            callCount = registryValues[clientIp] + 1
        else:
            callCount = 1
        winreg.SetValueEx(registryKey, clientIp, 0, winreg.REG_DWORD, callCount)

        clientConnection.send(str(callCount).encode())

    clientConnection.close()
