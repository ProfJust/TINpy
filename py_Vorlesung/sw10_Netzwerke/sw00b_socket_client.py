"""Test der Programme
Starten Sie zunächst den Server und anschließend den Client.

cd c:\\sciebo_robotik\\_TINpy\\_git\\TINpy\\py_Vorlesung\\sw10_Netzwerke\\
python sw00b_socket_client.py

"""

import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:   # TCP

    client.connect((HOST, PORT))

    client.sendall("Hallo Server!".encode("utf-8"))

    data = client.recv(1024)

    print("Empfangen:", data.decode("utf-8"))