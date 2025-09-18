import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 12345))
server.listen(1)

print("Server is waiting for a connection...")
conn, addr = server.accept()
print("Connected to:", addr)

while True:
    data = conn.recv(1024).decode()
    if data.lower == "exit":
        print("connection ended")
        break
    print("client", data)

    msg = input("Server: ")
    conn.send(msg.encode())
    if msg.lower() == "exit":
        break

conn.close()
