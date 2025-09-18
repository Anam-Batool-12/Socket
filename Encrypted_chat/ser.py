import socket
from cryptography.fernet import Fernet

key = b'H5ZQ4pG2rV9a1MSoZZ34JpDQjqlH6dT9YZRjP99YZhM=' 
cipher = Fernet(key)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 12345))
server.listen(1)
print("Server listening...")

conn, addr = server.accept()
print(f"Connected by {addr}")

while True:
    encrypted_msg = conn.recv(1024)
    if not encrypted_msg:
        break

    msg = cipher.decrypt(encrypted_msg).decode()
    print("Client:", msg)

    reply = input("You: ")
    encrypted_reply = cipher.encrypt(reply.encode())
    conn.sendall(encrypted_reply)
