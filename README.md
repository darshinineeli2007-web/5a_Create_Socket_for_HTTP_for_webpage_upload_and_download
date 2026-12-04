<<<<<<< HEAD
# 5A - Create Socket for HTTP for Webpage Upload and Download

## NAME
Neeli darshini

## REGISTER NUMBER
212225230200

## AIM
To write a Python program for socket for HTTP for webpage upload and download.

## ALGORITHM

1. Start the program.
2. Get the frame size from the user.
3. Create the frame based on the user request.
4. Send frames to the server from the client side.
5. If the frames reach the server, it will send an ACK signal to the client; otherwise, it will send a NACK signal.
6. Stop the program.

## PROGRAM
 server.py
```
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 8000))
server_socket.listen(1)

print("Server is waiting for client...")

client_socket, address = server_socket.accept()
print("Client connected:", address)

request = client_socket.recv(1024).decode()
print("Client Request:")
print(request)

response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n<h1>Hello from HTTP Server!</h1>"

client_socket.send(response.encode())

client_socket.close()
server_socket.close()

```
client.py
```

import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8000))

request = "GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
client_socket.send(request.encode())

response = client_socket.recv(4096).decode()
print("Server Response:")
print(response)

client_socket.close()

```
## OUTPUT

![alt text](image.png)
![alt text](image-1.png)

## RESULT

Thus, the socket for HTTP for webpage upload and download was created and executed successfully.
=======
# 5a_Create_Socket_for_HTTP_for_webpage_upload_and_download
## AIM :
To write a PYTHON program for socket for HTTP for web page upload and download
## Algorithm

1.Start the program.
<BR>
2.Get the frame size from the user
<BR>
3.To create the frame based on the user request.
<BR>
4.To send frames to server from the client side.
<BR>
5.If your frames reach the server it will send ACK signal to client otherwise it will send NACK signal to client.
<BR>
6.Stop the program
<BR>
## Program 
## OUTPUT
## Result
Thus the socket for HTTP for web page upload and download created and Executed
>>>>>>> 64c1a18b24733358d1593b004f32d7972d48b4f7
