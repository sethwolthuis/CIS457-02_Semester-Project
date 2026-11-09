from socket import *
import threading

# Define the port the server will use
serverPort = 12000

# Create a TCP server socket
serverSocket = socket(AF_INET, SOCK_STREAM)

# Bind the server socket to the specified port and start listening for incoming connections
serverSocket.bind(('', serverPort))
serverSocket.listen(1)

# Print a message telling the server is ready to receive connections
print('The server is ready to receive')

# Accept an incoming connection from a client and print the client's address
connectionSocket, addr = serverSocket.accept()
print('Connected to', addr)

#function to keep listening for messages from client
def receiveMessages():
    while True:
        sentence = connectionSocket.recv(1024).decode()
        if not sentence:
            break

        print('\nFrom Client:', sentence)

#starts a thread so the sever can listen for messages
receiveThread = threading.Thread(target=receiveMessages)
receiveThread.start()

#lets the server keep typing and sending messages
while True:
    reply = input('Type a message to the Client: ')
    connectionSocket.send(reply.encode())
