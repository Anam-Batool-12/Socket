import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('localhost', 12345))
server.listen(1)
print("server is listening")


conn, addr = server.accept()
print("connection from:", addr)


conn.sendall(b"Hello from Server!")
data = conn.recv(1024)
print("Client says:", data.decode())