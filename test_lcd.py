from machine import Pin
from time import ticks_ms, ticks_diff
from esp32_gpio_lcd import GpioLcd

DUREE = 50
ESSAIS = 5

lcd = GpioLcd(rs_pin=Pin(Pin.board.D10), enable_pin=Pin(Pin.board.D11),
              d4_pin=Pin(Pin.board.A4), d5_pin=Pin(Pin.board.A5),
              d6_pin=Pin(Pin.board.A6), d7_pin=Pin(Pin.board.A7),
              num_lines=2, num_columns=8)

HAUT, BAS, BON = chr(0), chr(1), chr(2)
lcd.custom_char(0, bytearray([0x04, 0x0E, 0x15, 0x04, 0x04, 0x04, 0x04, 0x00]))
lcd.custom_char(1, bytearray([0x04, 0x04, 0x04, 0x04, 0x15, 0x0E, 0x04, 0x00]))
lcd.custom_char(2, bytearray([0x00, 0x01, 0x03, 0x16, 0x1C, 0x08, 0x00, 0x00]))

lcd.clear()
lcd.move_to(0, 1)
lcd.putstr("3" + HAUT + "9" + BAS + "5" + BON + "4" + HAUT)

debut = ticks_ms()
dernier_affiche = -1

try:
    while True:
        restant = DUREE - ticks_diff(ticks_ms(), debut) // 1000
        if restant < 0:
            debut = ticks_ms()
            continue
        if restant != dernier_affiche:
            lcd.move_to(0, 0)
            lcd.putstr(f"T:{restant:2d} E:{ESSAIS}")
            dernier_affiche = restant
except KeyboardInterrupt:
    lcd.clear()
    print("Fin du test LCD")
