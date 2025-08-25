import socket
import os

# Enter Ubuntu VM IP here
SERVER_HOST = "192.168.31.42"   # Replace with your Ubuntu VM IP
SERVER_PORT = 5001

# Ask user for file
file_path = input("Enter file path to send: ")

if not os.path.exists(file_path):
    print("❌ File not found!")
    exit()

# Create socket
client_socket = socket.socket()
client_socket.connect((SERVER_HOST, SERVER_PORT))
print(f"📡 Connected to server {SERVER_HOST}:{SERVER_PORT}")

# Send filename
filename = os.path.basename(file_path)
client_socket.send(filename.encode())

# Send file data
with open(file_path, "rb") as f:
    while True:
        bytes_read = f.read(1024)
        if not bytes_read:
            break
        client_socket.sendall(bytes_read)

print(f"✅ File {filename} sent successfully!")

client_socket.close()
