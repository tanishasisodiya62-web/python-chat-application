Python Socket Chat Application

This is a simple client-server chat application using Python socket programming.

Requirements:
- Python 3.9.6

Files in this project:
- chat_server.py : Starts the server
- chat_client.py : Starts the client

How to run the project:

Step 1:
Open a terminal and run the server file:
python chat_server.py

Step 2:
Open another terminal and run the client file:
python chat_client.py

Step 3:
Start chatting.
Messages sent from client will be received by server and vice versa.

Exit condition:
- To end the chat, type:
  bye

When "bye" is typed:
- Client connection closes
- Server connection closes properly

This project demonstrates:
- Basic socket programming
- Client-server communication
- Error handling using try-except