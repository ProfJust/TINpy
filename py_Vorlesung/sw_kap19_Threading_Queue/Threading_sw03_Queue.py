import threading
import time
import queue

q = queue.Queue()
q = queue.Queue(maxsize=10)  # Speicherbedarf begrenzen
                             # Queue mit maximaler Größe von 10

def kamera_thread():
    while True:
        # Kamera auslesen und in die Queue legen
        bild_stream = "Bilddaten " + str(f"{time.time()%1000:.1f}")
        print(f"=> Daten in Queue speichern : {bild_stream}")
        q.put(bild_stream)  # Beispiel: Bilddaten in die Queue legen
        time.sleep(1)

def del_thread():
    while True:
        del_str = q.get()  # Beispiel: Daten aus der Queue entfernen
        print(f"<= Entferne Daten aus der Queue: {del_str}")
        time.sleep(3)

def get_thread():
    while True:
        # Daten aus der Queue auslesen
        try:
            bilddaten = q.get_nowait()
            print(f"Bilddaten empfangen: {bilddaten}")
        except queue.Empty:
            print("Queue ist leer")
        time.sleep(0.1)

# Threads definieren und starten
t1 = threading.Thread(target=kamera_thread)
t2 = threading.Thread(target=del_thread)
t3 = threading.Thread(target=get_thread)  # Beispiel: Daten aus der Queue auslesen
t1.start()
t2.start()
t3.start()




# Optional: t1.join(), t2.join() für das Blockieren des Hauptprozesses


# bilddaten = None

# def kamera_thread():
#     global bilddaten
#     while True:
#         bilddaten = kamera_auslesen()
#         time.sleep(1)

# def verarbeitung_thread():
#     while True:
#         print(bilddaten)
#         time.sleep(3)