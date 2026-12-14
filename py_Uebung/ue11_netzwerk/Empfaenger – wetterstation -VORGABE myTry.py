import socket
import json

PORT = 5000

# TODO: UDP-Socket erzeugen
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# TODO: Socket an Port 5000 binden
sock.bind(("0.0.0.0", PORT)) # Alle lokalen IPv4-Adressen (Wildcard-Adresse)
"""Ein UDP-Empfänger benötigt bind(),
 damit das Betriebssystem weiß, an welches Programm die auf Port 5000
   eintreffenden Datagramme weitergeleitet werden sollen."""

hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)

print("Dieser PC:", hostname, " IP:", ip, ", Warte auf Messwerte ...")

try:
    while True:

        # TODO: UDP-Datagramm empfangen
        data, addr = sock.recvfrom(1024)

        # TODO: Empfangene Bytes dekodieren
        nachricht = data.decode("utf-8")

        # TODO: JSON in Dictionary umwandeln
        messwerte = json.loads(nachricht)
        temperatur = messwerte["temperatur"]
        luftfeuchtigkeit = messwerte["luftfeuchtigkeit"]
        luftdruck = messwerte["luftdruck"]

        # TODO: Messwerte formatiert ausgeben
        print("-----------------------------------")
        print("Sender:", addr[0])
        print(f"Temperatur:       {temperatur:6.1f} °C")
        print(f"Luftfeuchtigkeit: {luftfeuchtigkeit:6.1f} %")
        print(f"Luftdruck:        {luftdruck:6.1f} hPa")

except KeyboardInterrupt:
    print("Wetteranzeige beendet")

finally:
    sock.close()