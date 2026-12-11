""""
cd .\\py_Vorlesung\\sw10_Netzwerke\\
python sw00b_socket_client.py
"""

import socket

PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))

print("Warte auf Messwerte ...")

while True:

    data, addr = sock.recvfrom(1024)

    temperatur = float(data.decode("utf-8"))

    print(f"Temperatur: {temperatur:.2f} °C")