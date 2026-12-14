import socket
import random
import time
import json

# Kommunikationsart auswählen:
# "UNICAST", "BROADCAST" oder "MULTICAST"
MODUS = "UNICAST"

PORT = 5000

# UDP-Socket erzeugen
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

if MODUS == "UNICAST":
    IP = "127.0.0.1"              # ZIEL Adresse

elif MODUS == "BROADCAST":
    IP = "255.255.255.255"
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

elif MODUS == "MULTICAST":
    IP = "239.10.10.10"
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 1)

else:
    raise ValueError("Unbekannter Kommunikationsmodus")

print("Wetterstation gestartet")
print("Modus:", MODUS)
print("Zieladresse:", IP)
print("Port:", PORT)

try:
    while True:

        # Zufällige Messwerte erzeugen
        temperatur = round(random.uniform(15.0, 30.0), 1)
        luftfeuchtigkeit = round(random.uniform(40.0, 80.0), 1)
        luftdruck = round(random.uniform(980.0, 1040.0), 1)

        # Messwerte in einem Dictionary speichern
        messwerte = {
            "temperatur": temperatur,
            "luftfeuchtigkeit": luftfeuchtigkeit,
            "luftdruck": luftdruck
        }

        # Dictionary in JSON-String umwandeln
        nachricht = json.dumps(messwerte)

        # String in Bytes umwandeln
        data = nachricht.encode("utf-8")

        # UDP-Datagramm senden
        sock.sendto(data, (IP, PORT))

        print("Gesendet:", nachricht)

        time.sleep(1)

except KeyboardInterrupt:
    print("Wetterstation beendet")

finally:
    sock.close()