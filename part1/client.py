from socket import*

#The client needs the server name and port so it knows where to connect
serverName = 'localhost'
serverPort = 12000

#create a TCP socket
clientSocket = socket(AF_INET, SOCK_STREAM)

#connect to our server
clientSocket.connect((serverName, serverPort))

# Type out a message to the server and send it/ turn it into bytes
message = input('Message to Server: ')
clientSocket.send(message.encode())

#Receive the server's reply and decode it to print it out
reply = clientSocket.recv(1024).decode()
print('From Server:', reply)

# Close connection to the server
clientSocket.close()