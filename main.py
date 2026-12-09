from machine import Pin, ADC, PWM
from time import ticks_ms, ticks_diff

CODE_SECRET = [6, 2, 5, 8]
ESSAIS_MAX = 5

DUREE_DEMARRAGE = 15000
DUREE_ARMEMENT = 10000
DUREE_DECOMPTE = 50000
DUREE_ALARME = 30000
DUREE_BIP = 500
DUREE_PIR = 3500
DUREE_PORTE = 500
ANTI_REBOND = 300
CLIGNOTEMENT = 400

AIMANT_PROCHE = 0
RGB_ALLUME = 0

FREQ_DECOMPTE = 1000
FREQ_ERREUR = 200
DUTY_SON = 512

BLANC = (1, 1, 1)
BLEU = (0, 0, 1)
JAUNE = (1, 1, 0)
ROUGE = (1, 0, 0)
VERT = (0, 1, 0)
NOIR = (0, 0, 0)

pir = Pin(Pin.board.D5, Pin.IN, Pin.PULL_DOWN)
hall = Pin(Pin.board.D9, Pin.IN, Pin.PULL_UP)
bouton = Pin(Pin.board.D6, Pin.IN, Pin.PULL_UP)

pot = ADC(Pin(Pin.board.A0))
pot.atten(ADC.ATTN_11DB)

buzzer = PWM(Pin(Pin.board.D7, Pin.OUT))
buzzer.duty(0)
del_arme = Pin(Pin.board.D8, Pin.OUT)
rgb = [Pin(Pin.board.D2, Pin.OUT), Pin(Pin.board.D3, Pin.OUT), Pin(Pin.board.D4, Pin.OUT)]

try:
    from esp32_gpio_lcd import GpioLcd
    lcd = GpioLcd(rs_pin=Pin(Pin.board.D10), enable_pin=Pin(Pin.board.D11),
                  d4_pin=Pin(Pin.board.A4), d5_pin=Pin(Pin.board.A5),
                  d6_pin=Pin(Pin.board.A6), d7_pin=Pin(Pin.board.A7),
                  num_lines=2, num_columns=8)
    lcd.clear()
except Exception as e:
    lcd = None
    print("ERREUR ecran :", e)

mode = ""
debut = 0
duree_attente = 0
texte_attente = ""
essais = 0
case = 0
essai = []
debut_bip = None
depuis = {"pir": None, "porte": None}
prev_bouton = 1
dernier_changement = 0
freq_actuelle = 0
ecran = ["", ""]


def couleur(c):
    for broche, allume in zip(rgb, c):
        broche.value(RGB_ALLUME if allume else 1 - RGB_ALLUME)


def son(freq):
    global freq_actuelle
    if freq == freq_actuelle:
        return
    freq_actuelle = freq
    if freq == 0:
        buzzer.duty(0)
    else:
        buzzer.freq(freq)
        buzzer.duty(DUTY_SON)


def afficher(ligne1, ligne2):
    if lcd is None:
        return
    for i, texte in enumerate((ligne1, ligne2)):
        texte = (texte + "        ")[:8]
        if texte != ecran[i]:
            lcd.move_to(0, i)
            lcd.putstr(texte)
            ecran[i] = texte


def secondes(ms):
    return (ms + 999) // 1000


def lire_chiffre():
    return min(9, max(0, pot.read() * 10 // 4096))


def confirme(nom, actif, duree):
    if not actif:
        depuis[nom] = None
        return False
    if depuis[nom] is None:
        depuis[nom] = ticks_ms()
    return ticks_diff(ticks_ms(), depuis[nom]) >= duree


def porte_ouverte():
    return confirme("porte", hall.value() != AIMANT_PROCHE, DUREE_PORTE)


def mouvement():
    return confirme("pir", pir.value() == 1, DUREE_PIR)


def bouton_appuye():
    global prev_bouton, dernier_changement
    cur = bouton.value()
    if cur == prev_bouton:
        return False
    maintenant = ticks_ms()
    stable = ticks_diff(maintenant, dernier_changement) >= ANTI_REBOND
    prev_bouton = cur
    dernier_changement = maintenant
    return cur == 0 and stable


SORTIES = {
    "ATTENTE": (0, BLANC, 0),
    "SURVEILLANCE": (1, BLEU, 0),
    "DECOMPTE": (1, JAUNE, FREQ_DECOMPTE),
    "ALARME": (1, ROUGE, 0),
    "DESARME": (0, VERT, 0),
}


def changer_mode(nouveau):
    global mode, debut
    mode = nouveau
    debut = ticks_ms()
    depuis["pir"] = None
    depuis["porte"] = None
    arme, c, freq = SORTIES[nouveau]
    del_arme.value(arme)
    couleur(c)
    son(freq)
    print("Mode :", nouveau)


def attendre(duree, texte):
    global duree_attente, texte_attente
    duree_attente = duree
    texte_attente = texte
    changer_mode("ATTENTE")


def commencer_decompte():
    global essais, case, essai, debut_bip
    essais = ESSAIS_MAX
    case = 0
    essai = [None] * 4
    debut_bip = None
    changer_mode("DECOMPTE")


def verifier_code():
    global essais, case, essai, debut_bip
    print("Essai :", essai)
    if essai == CODE_SECRET:
        changer_mode("DESARME")
        return
    essais -= 1
    if essais == 0:
        changer_mode("ALARME")
        return
    case = 0
    essai = [None] * 4
    debut_bip = ticks_ms()
    son(FREQ_ERREUR)


def ligne_code(chiffre, ecoule):
    ligne = ""
    for i in range(4):
        if i == case:
            c = str(chiffre) if (ecoule // CLIGNOTEMENT) % 2 == 0 else " "
        elif essai[i] is None:
            c = "_"
        else:
            c = str(essai[i])
        ligne += c + " "
    return ligne


def mode_attente(ecoule, appui):
    global debut
    if porte_ouverte():
        afficher("Porte", "ouverte")
        debut = ticks_ms()
        return
    restant = duree_attente - ecoule
    if restant <= 0:
        changer_mode("SURVEILLANCE")
        return
    s = secondes(restant)
    afficher(texte_attente, f"Att:{s:2d}s")


def mode_surveillance(ecoule, appui):
    afficher("Systeme", "arme")
    cause = None
    if mouvement():
        cause = "mouvement"
    elif porte_ouverte():
        cause = "porte ouverte"
    if cause:
        print("Declencheur :", cause)
        commencer_decompte()


def mode_decompte(ecoule, appui):
    global case, debut_bip
    if ecoule >= DUREE_DECOMPTE:
        print("Temps ecoule")
        changer_mode("ALARME")
        return
    if debut_bip is not None and ticks_diff(ticks_ms(), debut_bip) >= DUREE_BIP:
        debut_bip = None
        son(FREQ_DECOMPTE)
    chiffre = lire_chiffre()
    if appui:
        essai[case] = chiffre
        case += 1
        if case == 4:
            verifier_code()
            return
    s = secondes(DUREE_DECOMPTE - ecoule)
    afficher(f"T:{s:2d} E:{essais}", ligne_code(chiffre, ecoule))


def mode_alarme(ecoule, appui):
    if ecoule >= DUREE_ALARME:
        attendre(DUREE_ARMEMENT, "Armement")
        return
    son(800 + abs(ecoule % 1000 - 500) // 25 * 25)
    couleur(ROUGE if (ecoule // 250) % 2 == 0 else NOIR)
    s = secondes(DUREE_ALARME - ecoule)
    afficher("ALARME", f"Fin:{s:2d}s")


def mode_desarme(ecoule, appui):
    afficher("Desarme", "Btn=arme")
    if appui:
        attendre(DUREE_ARMEMENT, "Armement")


MODES = {
    "ATTENTE": mode_attente,
    "SURVEILLANCE": mode_surveillance,
    "DECOMPTE": mode_decompte,
    "ALARME": mode_alarme,
    "DESARME": mode_desarme,
}

def reprendre_apres_erreur(e):
    print("ERREUR :", e)
    try:
        ecran[0] = ""
        ecran[1] = ""
        attendre(DUREE_ARMEMENT, "Erreur")
    except Exception as e2:
        print("ERREUR :", e2)


def eteindre_tout():
    actions = (lambda: buzzer.duty(0), buzzer.deinit, lambda: del_arme.value(0),
               lambda: couleur(NOIR), lambda: lcd.clear() if lcd else None)
    for action in actions:
        try:
            action()
        except Exception as e:
            print("ERREUR arret :", e)


try:
    attendre(DUREE_DEMARRAGE, "Demarre")
    while True:
        try:
            appui = bouton_appuye()
            MODES[mode](ticks_diff(ticks_ms(), debut), appui)
        except Exception as e:
            reprendre_apres_erreur(e)
except KeyboardInterrupt:
    print("Fin du programme")
finally:
    eteindre_tout()
