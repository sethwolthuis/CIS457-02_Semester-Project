from socket import*
import threading

#The client needs the server name and port so it knows where to connect
serverName = input('Enter the server IP address: ')
serverPort = 12000

#create a TCP socket
clientSocket = socket(AF_INET, SOCK_STREAM)

#connect to the server
clientSocket.connect((serverName, serverPort))

#Will now keep listening for messages from the server
def receiveMessages():
    while True:
        reply = clientSocket.recv(1024).decode()

        if not reply:
            break
        print('\nGroup Chat:', reply)

#starts a thread so that the client can listen for messages
receiveThread = threading.Thread(target=receiveMessages)
receiveThread.start()

#keeps letting the client type and send out messages
while True:
    message = input('Type a message: ')
    clientSocket.send(message.encode())