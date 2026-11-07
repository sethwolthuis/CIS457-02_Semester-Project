"""
Server-side code for a simple TCP communication.
"""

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

# Receive the message from the client and print it
sentence = connectionSocket.recv(1024).decode()
print('From Client:', sentence)

# Tell the server to send a reply to the client
reply = input('Reply to client: ')
connectionSocket.send(reply.encode())

# Close the connection socket after sending the reply
connectionSocket.close()
