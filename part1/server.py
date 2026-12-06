from socket import *
import threading

#define the port the server will use
serverPort = 12000

#create a TCP server socket
serverSocket = socket(AF_INET, SOCK_STREAM)

#bind the server socket to the specified port and start listening for incoming connections
serverSocket.bind(('', serverPort))
serverSocket.listen(1)

#print a message telling the server is ready to receive connections
print('The server is ready to receive')

#creating a list to keep track of clients that connected to the server
clients = []

#function to keep listening for messages from clients
def receiveMessages(connectionSocket, addr):
    while True:
        sentence = connectionSocket.recv(1024).decode()
        if not sentence:
            break

        print('From', addr, ':', sentence)

        for client in clients:
            if client != connectionSocket:
                client.send(sentence.encode())

    clients.remove(connectionSocket)
    connectionSocket.close()
    print('Disconnected:', addr)


#loop forever accepting new clients and starting a new thread for each one
while True:
    connectionSocket, addr = serverSocket.accept()
    print('Connected to:', addr)

    clients.append(connectionSocket)

    #starts a thread so the server can listen for messages
    receiveThread = threading.Thread(
        target=receiveMessages, args=(connectionSocket, addr))
    receiveThread.start()
