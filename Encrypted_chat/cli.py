import socket
from cryptography.fernet import Fernet

key = b'H5ZQ4pG2rV9a1MSoZZ34JpDQjqlH6dT9YZRjP99YZhM=' 
cipher = Fernet(key)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 12345))
print("Connected to server!")

while True:
    msg = input("You: ")
    encrypted_msg = cipher.encrypt(msg.encode())
    client.sendall(encrypted_msg)

    encrypted_reply = client.recv(1024)
    reply = cipher.decrypt(encrypted_reply).decode()
    print("Server:", reply)
