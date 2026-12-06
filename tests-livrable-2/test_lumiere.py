from machine import Pin, ADC
from time import ticks_ms, ticks_diff

SEUIL = 300
DUREE_CALIBRATION = 1000
INTERVALLE = 200

capteur = ADC(Pin(Pin.board.A1))
capteur.atten(ADC.ATTN_11DB)

print("Calibration : ne pas toucher au capteur ni a la lumiere...")
total = 0
nb = 0
debut = ticks_ms()
while ticks_diff(ticks_ms(), debut) < DUREE_CALIBRATION:
    total += capteur.read()
    nb += 1
reference = total // nb
print("Reference (lumiere normale) :", reference)
if reference == 0 or reference == 4095:
    print("ATTENTION : piece trop sombre ou trop eclairee, ou capteur mal branche (S->A1, V->3V3, G->GND)")

total = 0
nb = 0
dernier = ticks_ms()

try:
    while True:
        total += capteur.read()
        nb += 1
        if ticks_diff(ticks_ms(), dernier) >= INTERVALLE:
            valeur = total // nb
            total = 0
            nb = 0
            ecart = abs(valeur - reference)
            if ecart > SEUIL:
                etat = "lumiere changee"
            else:
                etat = "lumiere normale"
            print("Valeur :", valeur, " Ecart :", ecart, " ->", etat)
            dernier = ticks_ms()
except KeyboardInterrupt:
    print("Fin du test lumiere")
