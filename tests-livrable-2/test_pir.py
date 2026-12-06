from machine import Pin
from time import ticks_ms

pir = Pin(Pin.board.D5, Pin.IN)

print("Attendre environ 60 s que le PIR se stabilise...")

prev = pir.value()

try:
    while True:
        cur = pir.value()
        if cur == 1 and prev == 0:
            print(ticks_ms() // 1000, "s : mouvement detecte")
        elif cur == 0 and prev == 1:
            print(ticks_ms() // 1000, "s : plus de mouvement")
        prev = cur
except KeyboardInterrupt:
    print("Fin du test PIR")
