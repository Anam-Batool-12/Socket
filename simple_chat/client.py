import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 12345))

print("Connected to the server! Type 'exit' to quit.\n")

while True:
    # Send message
    msg = input("Client: ")
    client.send(msg.encode())
    if msg.lower() == "exit":
        break

    # Receive reply
    data = client.recv(1024).decode()
    if data.lower() == "exit":
        print("Server ended the chat.")
        break
    print("Server:", data)

client.close()
