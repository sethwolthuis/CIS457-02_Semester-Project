# CIS457-02_Semester-Project
Team: Seth Wolthuis, Poom Wongvilart, Andrew Sihavong, Aiden Woodland

## Part 1

This part will use a TCP client and server to send messages between each other and then close the connection.

### How to run

1. Run server first:
   py server.py

2. Run the client in another terminal:
   py client.py

3. Type a message from the client.

4. Type a reply from the server.

5. Connection closes.

## Part 2

Part 2 will allow the client and server to keep sending messages without closing after just one message.

Threading is used so each side can listen for incoming messages while still being able to type and send messages

### How to run

1. Run the server first:

   py server.py

2. Run the client in a different terminal:

   py client.py

3. Type messages from either the client or server.

4. Both sides can continue sending messages without having to take turns.

## Part 3

Part 3 will allow multiple clients to connect to the server and chat with each other.

Threading is used so the server can listen to multiple clients at the same time. The server will receive messages from a client and send them to the other clients.

### How to run

1. Run the server first:

   py server.py

2. Run the client in multiple terminals:

   py client.py

3. When the client asks for the server IP address, type 'localhost' if the server is on the same computer or type the IPv4 address of the computer running the server.py file.
  
4. Type a message from any client.

5. All other clients will receive the message.

6. Clients can continue chatting without having to take turns.

## Bonus Points

The client asks for the server's IP address when it starts, so it can connect to a server started from another computer.

1. On the server computer, run 'ipconfig' and find the IPv4 address.

2. run 'py server.py' on that computer

3. On the other computer, run 'py client.py' and enter the server computer's IPv4 address

4. Both computers must be on the same network
