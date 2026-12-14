import socket
import random
import time
import json

IP = "127.0.0.1"   # ZIEL Adresse
PORT = 5000

# TODO: UDP-Socket erzeugen IPv4 UDP
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

"""Bei einem UDP-Sender bind() nicht erforderlich. 
Das Betriebssystem weist dem Socket beim Senden automatisch einen freien lokalen Port 
zu und wählt anhand der Routing-Tabelle eine geeignete Quell-IP-Adresse."""

try:
    while True:

        # TODO: Zufällige Messwerte erzeugen
        temperatur =       round(random.uniform(15.0, 30.0), 1)
        luftfeuchtigkeit = round(random.uniform(40.0, 80.0), 1)
        luftdruck =        round(random.uniform(980.0, 1040.0), 1)

        # Dictionary
        messwerte = {
            "temperatur": temperatur,
            "luftfeuchtigkeit": luftfeuchtigkeit,
            "luftdruck": luftdruck
        }
        # print("Dictionary",messwerte)
        
        # # TODO: Dictionary in JSON umwandeln
        nachricht = json.dumps(messwerte)
        # print("JSON", nachricht)

        # # TODO: JSON-String in Bytes umwandeln
        data = nachricht.encode("utf-8")

        # TODO: Daten über UDP senden
        sock.sendto(data, (IP, PORT))

        print("Gesendet:", messwerte)

        time.sleep(1)

except KeyboardInterrupt:
    print("Wetterstation beendet")

finally:
    sock.close()