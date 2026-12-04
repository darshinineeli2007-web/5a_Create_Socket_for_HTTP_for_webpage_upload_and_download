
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
