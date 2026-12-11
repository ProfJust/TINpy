# udp_multicast_receiver.py
import socket

IP = "239.10.10.10"
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Mehrere Multicast-Empfänger auf einem PC ermöglichen
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

sock.bind(("0.0.0.0", PORT))

# Multicast-Gruppe beitreten
gruppe = socket.inet_aton(IP)
interface = socket.inet_aton("0.0.0.0")

sock.setsockopt(
    socket.IPPROTO_IP,
    socket.IP_ADD_MEMBERSHIP,
    gruppe + interface
)

print("Warte auf Multicast-Nachrichten ...")

while True:

    data, addr = sock.recvfrom(1024)

    temperatur = float(data.decode("utf-8"))

    print(f"Temperatur: {temperatur:.2f} °C")