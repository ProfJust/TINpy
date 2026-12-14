import socket
import random
import time
import json

IP = "127.0.0.1"
PORT = 5000

# TODO: UDP-Socket erzeugen

while True:

    # TODO: Zufällige Messwerte erzeugen

    messwerte = {
        "temperatur": 0.0,
        "luftfeuchtigkeit": 0.0,
        "luftdruck": 0.0
    }

    # TODO: Dictionary in JSON umwandeln

    # TODO: JSON-String in Bytes umwandeln

    # TODO: Daten über UDP senden

    print("Gesendet:", messwerte)

    time.sleep(1)