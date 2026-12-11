# udp_multicast_sender.py 
import socket
import time
import random

IP = "239.10.10.10"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Multicast auf das lokale Netzwerk begrenzen
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 1)

while True:

    temperatur = random.uniform(20.0, 25.0)
    nachricht = f"{temperatur:.2f}"

    sock.sendto(nachricht.encode("utf-8"), (IP, PORT))

    print("Gesendet:", nachricht)

    time.sleep(1)