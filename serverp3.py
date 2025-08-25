import socket

# Server settings
HOST = "0.0.0.0"   # Listen on all interfaces
PORT = 5001

# Create socket
server_socket = socket.socket()
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"📡 Server listening on {HOST}:{PORT}")

conn, addr = server_socket.accept()
print(f"✅ Connection from {addr}")

# Receive file info
filename = conn.recv(1024).decode()
print(f"📂 Receiving file: {filename}")

with open("received_" + filename, "wb") as f:
    while True:
        data = conn.recv(1024)
        if not data:
            break
        f.write(data)

print(f"✅ File {filename} received successfully!")

conn.close()
server_socket.close()
