""""
cd .\\py_Vorlesung\\sw10_Netzwerke\\
python sw01a_UDP_sender.py
"""

import socket
import time
import random

IP = "127.0.0.1"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # UDP

while True:

    temperatur = random.uniform(20.0, 25.0)
    nachricht = f"{temperatur:.2f}"

    sock.sendto(nachricht.encode("utf-8"), (IP, PORT))

    print("Gesendet:", nachricht)

    time.sleep(1)