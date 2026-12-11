""""
cd .\\py_Vorlesung\\sw10_Netzwerke\\
python sw00b_socket_client.py
"""

import socket

HOST = "0.0.0.0"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:   # TCP

    server.bind((HOST, PORT))
    server.listen(1)

    print("Warte auf Verbindung ...")

    conn, addr = server.accept()

    with conn:
        print("Verbunden mit:", addr)

        data = conn.recv(1024)
        print("Empfangen:", data.decode("utf-8"))

        conn.sendall("Hallo Client!".encode("utf-8"))