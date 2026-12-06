from machine import Pin, PWM
from time import ticks_ms, ticks_diff

DUTY_SON = 512

SEQUENCE = [
    (300, 1000),
    (2000, 1000),
    (200, 500),
    (0, 1000),
]

buzzer = PWM(Pin(Pin.board.D7, Pin.OUT))
buzzer.duty(0)

def jouer(freq):
    if freq == 0:
        buzzer.duty(0)
    else:
        buzzer.freq(freq)
        buzzer.duty(DUTY_SON)
    print("Frequence :", freq, "Hz")

etape = 0
jouer(SEQUENCE[etape][0])
debut = ticks_ms()

try:
    while True:
        duree = SEQUENCE[etape][1]
        if ticks_diff(ticks_ms(), debut) >= duree:
            etape = (etape + 1) % len(SEQUENCE)
            jouer(SEQUENCE[etape][0])
            debut = ticks_ms()
except KeyboardInterrupt:
    buzzer.duty(0)
    buzzer.deinit()
    print("Fin du test buzzer")
