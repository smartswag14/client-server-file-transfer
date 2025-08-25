# 📂 Python File Transfer Application

A simple **Client-Server File Transfer Application** built with Python sockets.  
This project demonstrates basic networking concepts such as socket programming, TCP connections, and data transfer between two machines.

---

## 🚀 Features
- Transfer files from **Windows client** to **Ubuntu server** (or vice versa).
- Works across systems in the **same LAN/VM network**.
- Supports **any file type** (text, images, PDFs, etc.).
- Simple and lightweight implementation using Python's built-in `socket` library.

---

## 🛠️ Requirements
- Python 3 installed on both systems
- Two systems in the same network (tested with **Windows 11 client** and **Ubuntu VM server**)
- Open port (default: **5001**)

---

## ⚙️ Setup & Usage

### 1. Run the Server (Ubuntu VM)
python3 server.py
Server starts and waits for connections:

📡 Server listening on 0.0.0.0:5001

2. Run the Client (Windows)
python client.py


Enter file path to send:

Enter file path to send: C:\Users\devpr\Desktop\test.txt

3. Output

The server saves the received file in the current directory.

Example:

✅ Received file: test.txt (12 KB)

🔧 Configuration

Update SERVER_HOST in client.py with the Ubuntu VM IP:

SERVER_HOST = "192.168.56.110"  # Replace with your server IP
SERVER_PORT = 5001


To find Ubuntu IP:

ip a

📡 Networking Notes

Ensure VM is in Bridged Adapter or Host-Only Adapter mode for connectivity.

Allow port 5001 in Ubuntu firewall:

sudo ufw allow 5001

📸 Sample Demo

Client sends file:

Enter file path to send: C:\Users\devpr\Desktop\hello.txt
✅ File hello.txt sent successfully!


Server receives file:

📡 Connection from 192.168.56.1:50512
✅ Received file: hello.txt (5 KB)

📂 Project Structure
.
├── server.py   # Server script (runs on Ubuntu VM)
├── client.py   # Client script (runs on Windows)
└── README.md   # Project documentation

🌟 Future Improvements

Add progress bar for large file transfers

Support multiple clients simultaneously

Add encryption for secure transfers

👨‍💻 Author

Developed by Pravin

Part of Networking Projects Portfolio
