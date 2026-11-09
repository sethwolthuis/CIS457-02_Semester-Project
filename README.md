# CIS457-02_Semester-Project

## Part 1

This part will use a TCP client and server to send messages between each other and then close the conenction.

### How to run

1. Run server first:
py server.py

2. Run the client in another terminal:
py client.py

3. Type a message from the client.

4. Type a reply from the server.

5. Conenction closes.

## Part 2

Part 2 will allow the client and server to keep sending messages without closing after just one message.

Threading is used so each side can listen for incoming messages while still being able  to type and send messages

### How to run

1. Run the server first:

    py server.py

2. Run the client in a different terminal:

    py client.py

3. Type messages from either the client or server.

4. Both sides can continue sending messages without having to take turns.
