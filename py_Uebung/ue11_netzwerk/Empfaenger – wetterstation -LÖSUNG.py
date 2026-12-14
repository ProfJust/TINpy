import socket
import json

# Kommunikationsart auswählen:
# "UNICAST", "BROADCAST" oder "MULTICAST"
MODUS = "UNICAST"

PORT = 5000
MULTICAST_IP = "239.10.10.10"

# Grenzwerte
MAX_TEMPERATUR = 28.0
MAX_LUFTFEUCHTIGKEIT = 75.0
TIMEOUT = 3.0

# UDP-Socket erzeugen
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

if MODUS == "MULTICAST":
    # Mehrere Empfänger auf einem Rechner ermöglichen
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Socket an alle lokalen Netzwerkinterfaces binden
sock.bind(("0.0.0.0", PORT))  # Alle lokalen IPv4-Adressen (Wildcard-Adresse)

if MODUS == "MULTICAST":

    # Multicast-Gruppe beitreten
    gruppe = socket.inet_aton(MULTICAST_IP)
    interface = socket.inet_aton("0.0.0.0")

    sock.setsockopt(
        socket.IPPROTO_IP,
        socket.IP_ADD_MEMBERSHIP,
        gruppe + interface
    )

# Maximale Wartezeit beim Empfang
sock.settimeout(TIMEOUT)

print("Wetteranzeige gestartet")
print("Modus:", MODUS)
print("Port:", PORT)
print("Warte auf Messwerte ...")

try:
    while True:

        try:
            # UDP-Datagramm empfangen
            data, addr = sock.recvfrom(1024)

            # Bytes in String umwandeln
            nachricht = data.decode("utf-8")

            # JSON-String in Dictionary umwandeln
            messwerte = json.loads(nachricht)

            # Einzelne Messwerte auslesen
            temperatur = messwerte["temperatur"]
            luftfeuchtigkeit = messwerte["luftfeuchtigkeit"]
            luftdruck = messwerte["luftdruck"]

            # Messwerte anzeigen
            print("-----------------------------------")
            print("Sender:", addr[0])
            print(f"Temperatur:       {temperatur:6.1f} °C")
            print(f"Luftfeuchtigkeit: {luftfeuchtigkeit:6.1f} %")
            print(f"Luftdruck:        {luftdruck:6.1f} hPa")

            # Grenzwertüberwachung
            if temperatur > MAX_TEMPERATUR:
                print("ALARM: Temperatur zu hoch!")

            if luftfeuchtigkeit > MAX_LUFTFEUCHTIGKEIT:
                print("ALARM: Luftfeuchtigkeit zu hoch!")

        except socket.timeout:
            print("ALARM: Kommunikationsfehler!")

        except (ValueError, KeyError, TypeError):
            print("Fehler: Ungültige Messdaten empfangen")

except KeyboardInterrupt:
    print("Wetteranzeige beendet")

finally:
    sock.close()