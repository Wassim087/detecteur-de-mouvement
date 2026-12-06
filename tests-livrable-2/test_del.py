from machine import Pin
from time import ticks_ms, ticks_diff

INTERVALLE = 500

led = Pin(Pin.board.D8, Pin.OUT)

etat = 0
dernier = ticks_ms()

try:
    while True:
        if ticks_diff(ticks_ms(), dernier) >= INTERVALLE:
            etat = 1 - etat
            led.value(etat)
            print("DEL allumee" if etat == 1 else "DEL eteinte")
            dernier = ticks_ms()
except KeyboardInterrupt:
    led.value(0)
    print("Fin du test DEL")
