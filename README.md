# Détecteur de mouvement à code

Projet final du cours 420-314 Plateformes embarquées (automne 2026), sur Arduino Nano ESP32 en MicroPython.

## Membres

- Wassim
- Hussein

## But du projet

Le but du projet est de protéger une pièce contre une intrusion, comme un petit système d'alarme de maison. Quand le système est armé, il surveille la pièce : dès qu'il détecte un mouvement ou que la porte s'ouvre (l'aimant s'éloigne du capteur), un décompte de 50 secondes commence et le buzzer sonne. Pour désarmer le système, la personne doit entrer le bon code à 4 chiffres avec un potentiomètre et un bouton, avec 5 essais au maximum. Si le temps finit ou si les 5 essais sont ratés, l'alarme se déclenche : une sirène et une lumière rouge qui clignote. L'écran LCD affiche le temps et les essais qui restent.

## Utilisation

- **Code secret : `6258`** (la constante `CODE_SECRET`, au début de [`main.py`](main.py)).
- **Démarrer :** brancher la carte. `main.py` démarre tout seul. L'écran affiche `Demarre` et compte 15 secondes, puis le système s'arme (`Systeme arme`, DEL RGB bleue).
- **Entrer le code pendant le décompte :** tourner le potentiomètre du code pour choisir le chiffre (de 0 à 9) qui clignote dans la case active, puis appuyer sur le bouton pour le valider. Après le 4e chiffre, le code est vérifié.
- **Bon code :** `Desarme` (DEL RGB verte). Un appui sur le bouton réarme le système après 10 secondes (`Armement`).
- **Mauvais code :** un bip grave et un essai de moins. Après 5 mauvais codes, ou après 50 secondes, l'alarme sonne pendant 30 secondes, puis le système se réarme tout seul.

## Matériel

| Pièce | Rôle dans le projet | Broche |
|---|---|---|
| Arduino Nano ESP32 (ABX00083) | Microcontrôleur, MicroPython v1.29.0 | — |
| PIR Motion Sensor, Keyestudio (Ks0052) | Capteur **numérique** : détecte un mouvement | D5 |
| « Hall Magnetic Sensor », Keyestudio (Ks0020), et un aimant | Capteur **numérique** : porte fermée ou ouverte. Le module est en fait un interrupteur à lame souple (*reed*) : l'aimant ferme le contact | D9 |
| Potentiomètre (module à 3 broches S, V, G) | Entrée **analogique** : choisir le chiffre du code (0 à 9) | A0 |
| Bouton-poussoir, Keyestudio | Valider un chiffre, réarmer le système | D6 |
| Buzzer passif, Keyestudio | Sortie **PWM** : son du décompte, bip d'erreur, sirène | D7 |
| DEL blanche, Keyestudio (White LED Module) | Sortie **numérique** : système armé | D8 |
| DEL RGB, Keyestudio (anode commune) | Couleur du mode | D2, D3, D4 |
| Écran LCD 0802A (8 × 2, contrôleur HD44780) | **Composant nouveau** : temps, essais et code | D10, D11, A4 à A7 |
| 2e potentiomètre | Contraste de l'écran | broche 3 de l'écran |
| Breadboard, fils, câble USB-C | Montage et alimentation | — |

## Branchements

![Schéma de câblage](schema-cablage.svg)

**Alimentation :** 3V3 de la carte → bande + ; GND → bande −. Chaque module : V (ou +) → bande +, G (ou −) → bande −. Seule la broche 2 de l'écran va sur VBUS (5 V).

| Pièce | Broche du module → broche de la carte |
|---|---|
| PIR | S → **D5** |
| Bouton | S → **D6** |
| Buzzer passif | S → **D7** |
| DEL blanche « armé » | S → **D8** |
| Capteur « Hall » (porte) | S → **D9** |
| DEL RGB | R → **D2**, G → **D3**, B → **D4**, V → bande + (anode commune). Sur le module, l'ordre des broches est V, B, R, G : il faut suivre les lettres |
| Potentiomètre du code | S → **A0** |
| Potentiomètre de contraste | S → broche 3 de l'écran |

| Écran 0802A | Va à |
|---|---|
| 1 (VSS) | bande − (GND) |
| 2 (VDD) | **VBUS** (5 V) |
| 3 (V0) | S du potentiomètre de contraste |
| 4 (RS) | **D10** |
| 5 (RW) | bande − (GND) : l'écran ne fait que recevoir, il ne renvoie jamais 5 V vers la carte |
| 6 (E) | **D11** |
| 7 à 10 | rien (mode 4 bits) |
| 11, 12, 13, 14 (D4 à D7) | **A4, A5, A6, A7** |

**Sécurité électrique :** toutes les broches de l'ESP32 fonctionnent en 3,3 V (fiche Arduino, section 11.2). Tous les capteurs sont donc alimentés en 3,3 V. Il faut faire les branchements avec le USB débranché.

## Installation et exécution

1. Faire les branchements avec le USB **débranché** (voir le schéma ci-dessus).
2. La carte doit avoir MicroPython (nous avons utilisé la version 1.29.0). Sur l'ordinateur : VS Code avec l'extension Pymakr.
3. Ouvrir le dossier `detecteur-de-mouvement` dans VS Code, brancher la carte et la connecter dans Pymakr. Le terminal doit afficher `ttyACM0 / detecteur-de-mouvement`.
4. Envoyer sur la carte **ces 3 fichiers, un à la fois** (clic droit sur le fichier → Pymakr → *Upload to device*) : `lcd_api.py`, `esp32_gpio_lcd.py` et `main.py`. Pendant nos tests, un envoi de tout le projet a effacé les fichiers déjà sur la carte : il a fallu renvoyer ces 3 fichiers.
5. **Exécuter :** débrancher, puis rebrancher le USB. `main.py` démarre tout seul, sans VS Code (fonctionnement autonome). Pour voir les messages de la console, on peut aussi faire clic droit sur `main.py` → Pymakr → *Run file on device*.
6. **Arrêter :** `Ctrl + C` dans le terminal Pymakr. Le programme éteint le buzzer, les DEL et l'écran.
7. **Changer le code secret ou un délai :** modifier la constante au début de `main.py` (par exemple `CODE_SECRET` ou `DUREE_DECOMPTE`), puis renvoyer `main.py` sur la carte.

## Fonctions principales

Le programme est une **machine à états** : la variable `mode` contient le mode actuel, et le dictionnaire `MODES` associe chaque mode à sa fonction. La boucle principale fait seulement 2 choses : lire le bouton, puis appeler la fonction du mode actuel avec le temps écoulé depuis le début du mode. Il n'y a aucun `sleep` : les délais sont mesurés avec `ticks_ms()` et `ticks_diff()`.

```mermaid
stateDiagram-v2
    [*] --> ATTENTE : branchement (15 s)
    ATTENTE --> SURVEILLANCE : fin de l'attente, porte fermée
    SURVEILLANCE --> DECOMPTE : mouvement (3,5 s) ou porte ouverte (0,5 s)
    DECOMPTE --> DESARME : bon code
    DECOMPTE --> ALARME : 5 mauvais codes ou 50 s
    ALARME --> ATTENTE : après 30 s (réarmement, 10 s)
    DESARME --> ATTENTE : bouton (réarmement, 10 s)
```

| Mode | Écran | DEL RGB | Son | DEL « armé » |
|---|---|---|---|---|
| ATTENTE | `Demarre` ou `Armement` / `Att:15s` (`Porte` / `ouverte` si la porte est ouverte) | blanche | — | éteinte |
| SURVEILLANCE | `Systeme` / `arme` | bleue | — | allumée |
| DECOMPTE | `T:50 E:5` / le code en cours (la case active clignote) | jaune | continu (1000 Hz), bip grave (200 Hz) après un mauvais code | allumée |
| ALARME | `ALARME` / `Fin:30s` | rouge qui clignote | sirène (800 à 1300 Hz) | allumée |
| DESARME | `Desarme` / `Btn=arme` | verte | — | éteinte |

| Fonction | Rôle |
|---|---|
| `mode_attente`, `mode_surveillance`, `mode_decompte`, `mode_alarme`, `mode_desarme` | Une fonction par mode : elle lit les entrées, met l'écran à jour et décide du mode suivant |
| `changer_mode` | Change de mode : note l'heure de départ et règle les sorties du nouveau mode (table `SORTIES` : DEL « armé », couleur, son) |
| `attendre` | Lance une attente (`Demarre` 15 s, `Armement` 10 s ou `Erreur` 10 s) avant la surveillance |
| `commencer_decompte`, `verifier_code`, `ligne_code` | Le code : remettre les 4 cases à zéro, comparer l'essai avec `CODE_SECRET`, construire la ligne du code avec la case qui clignote |
| `lire_chiffre` | **Conversion** : valeur de l'ADC (0 à 4095) → chiffre de 0 à 9, ramené entre 0 et 9 |
| `confirme`, `mouvement`, `porte_ouverte` | **Filtrage** : un capteur compte seulement s'il reste actif assez longtemps (PIR 3,5 s, porte 0,5 s) |
| `bouton_appuye` | Détecte un appui (front 1 → 0) avec un anti-rebond de 0,3 s |
| `afficher`, `secondes` | Écrire les 2 lignes de l'écran (seulement si elles ont changé) ; arrondir le temps qui reste en secondes |
| `son`, `couleur` | Commander le buzzer (fréquence PWM) et la DEL RGB |
| `reprendre_apres_erreur`, `eteindre_tout` | Gestion des erreurs : réarmer le système après une erreur ; tout éteindre à l'arrêt |

**Trajet d'une donnée, du capteur à l'actionneur (exemple du PIR) :** le PIR met D5 à 1 → `mouvement()` appelle `confirme()`, qui vérifie que D5 reste à 1 pendant 3,5 s → `mode_surveillance()` appelle `commencer_decompte()` → `changer_mode("DECOMPTE")` lit la table `SORTIES` : la DEL « armé » reste allumée, la DEL RGB devient jaune et le buzzer joue 1000 Hz.

## Limites connues

- **Écran débranché :** le programme ne peut pas le savoir (R/W est relié à GND, l'écran ne répond jamais).
- **PIR débranché :** il donne la même valeur que « pas de mouvement ». La porte est quand même surveillée.
- **Champ du PIR :** il voit à 100° jusqu'à 3 ou 4 m (fiche Keyestudio), et même à travers certains plastiques. Dans la maquette, il doit regarder l'intérieur de la pièce, sinon il voit les personnes autour.
- **Aimant :** notre aimant (un aimant de frigo) est faible. Il doit être tout près du tube en verre du capteur pour fermer le contact.
- **Potentiomètre :** à la frontière entre deux chiffres, la valeur peut hésiter (bruit de l'ADC). Il faut regarder le chiffre qui clignote avant d'appuyer.
- **Code secret :** il est écrit dans `main.py`. Pour le changer, il faut modifier le code et le renvoyer sur la carte.
- **Plus de calibration :** depuis le retrait du capteur de lumière, aucune donnée n'est calibrée. Les données sont traitées par conversion (potentiomètre) et par filtrage (PIR, porte, bouton).
- **Alimentation :** seulement par le USB. Après une coupure, le système redémarre seul et se réarme après 15 s.

## Livrables

- **Livrable 1 — Choix de projet et plan de projet :** [detecteur-de-mouvement.pdf](detecteur-de-mouvement.pdf) (mis à jour le 6 décembre 2026 avec les changements du livrable 2)
- **Livrable 2 — Prototype des entrées et sorties :** voir la section [Livrable 2](#livrable-2--prototype-des-entrées-et-sorties) ci-dessous
- **Livrable 3 — Intégration :** le programme principal [`main.py`](main.py) (voir [Utilisation](#utilisation) ci-dessus et la section [Livrable 3](#livrable-3--changements-depuis-le-livrable-2) ci-dessous)
- **Livrable 4 — Remise finale :** ce README (matériel, branchements, installation, fonctions principales, limites), le [schéma de câblage](schema-cablage.svg), le [journal de contribution](journal-contribution.md) et la maquette, présentée au prof le 10 décembre

## Livrable 2 — Prototype des entrées et sorties

Chaque pièce est testée **seule**, avec son propre fichier : les deux capteurs sont lus séparément et les deux sorties sont commandées séparément. Aucun test n'utilise `sleep` : le temps est géré avec `ticks_ms()` et `ticks_diff()`.

| Exigence de l'énoncé | Pièce | Broche | Fichier | Résultat sur la vraie carte |
|---|---|---|---|---|
| Capteur analogique | Capteur de lumière TEMT6000 (Keyestudio) | A1 | [`tests-livrable-2/test_lumiere.py`](tests-livrable-2/test_lumiere.py) | ✅ 6 décembre 2026 |
| Capteur numérique | PIR Motion Sensor (Keyestudio) | D5 | [`tests-livrable-2/test_pir.py`](tests-livrable-2/test_pir.py) | ✅ 5 décembre 2026 |
| Sortie analogique (PWM) | Passive Buzzer (Keyestudio) | D7 | [`tests-livrable-2/test_buzzer.py`](tests-livrable-2/test_buzzer.py) | ✅ 5 décembre 2026 |
| Sortie numérique | White LED Module (Keyestudio) | D8 | [`tests-livrable-2/test_del.py`](tests-livrable-2/test_del.py) | ✅ 5 décembre 2026 |
| Composant nouveau | Écran LCD 0802A (8 × 2, contrôleur HD44780) | D10, D11, A4 à A7 | [`test_lcd.py`](test_lcd.py) | ✅ 6 décembre 2026 |

### Comment lancer un test

1. Ouvrir le dossier du dépôt dans VS Code, avec l'extension Pymakr.
2. Brancher la carte en USB et la connecter au projet **detecteur-de-mouvement**. Le titre du terminal Pymakr doit être `ttyACM0 / detecteur-de-mouvement`.
3. **Pour l'écran seulement :** envoyer d'abord `lcd_api.py` et `esp32_gpio_lcd.py` sur la carte (clic droit → Pymakr → *Upload to device*).
4. Clic droit sur le fichier du test → Pymakr → *Run file on device*.
5. Pour arrêter le test : `Ctrl + C` dans le terminal. Le test affiche alors « Fin du test » : la DEL et le buzzer s'éteignent, et l'écran s'efface.

Toujours brancher les fils quand le câble USB est débranché.

### Test 1 — Sortie numérique : la DEL

- **Branchement :** S → D8, + → 3V3, - → GND.
- **Fichier :** `tests-livrable-2/test_del.py`
- **Ce qu'on doit voir :** la DEL s'allume et s'éteint toutes les 0,5 s, et la console affiche « DEL allumee » puis « DEL eteinte ».
- **Résultat :** ✅ conforme.

### Test 2 — Sortie PWM : le buzzer

- **Branchement :** S → D7, + → 3V3, - → GND.
- **Fichier :** `tests-livrable-2/test_buzzer.py`
- **Ce qu'on doit entendre, en boucle :** 300 Hz pendant 1 s (grave), 2000 Hz pendant 1 s (aigu), 200 Hz pendant 0,5 s, puis 1 s de silence. La fréquence (`freq`) choisit la note, et le rapport cyclique `duty(512)` (50 %) produit le son. `duty(0)` coupe le son.
- **Résultat :** ✅ les sons grave et aigu sont différents, ce qui confirme que le buzzer est **passif** : c'est le PWM qui choisit la note.

### Test 3 — Capteur numérique : le détecteur de mouvement (PIR)

- **Branchement :** S → D5, + → 3V3, - → GND.
- **Fichier :** `tests-livrable-2/test_pir.py`
- **Quoi faire :** attendre environ 60 s sans passer devant le capteur (il se stabilise), puis passer la main devant le dôme blanc.
- **Ce qu'on doit voir :** « mouvement detecte » quand la main passe, puis « plus de mouvement » quelques secondes après. Le programme compare la valeur précédente (`prev`) et la valeur actuelle (`cur`) : il affiche un message seulement quand l'état change (détection de front).
- **Pourquoi 3V3 :** selon la fiche Keyestudio, le module accepte de 3,3 V à 18 V et sa sortie monte à 3 V, ce qui est sans danger pour la carte.
- **Résultat :** ✅ conforme.

### Test 4 — Capteur analogique : la lumière (TEMT6000)

- **Branchement :** S → A1, V → 3V3, G → GND. Jamais VBUS : selon la fiche de la carte, toutes ses broches fonctionnent en 3,3 V.
- **Fichier :** `tests-livrable-2/test_lumiere.py`
- **Calibration :** au démarrage, le programme fait la moyenne de toutes les lectures pendant 1 s. Cette moyenne est la **référence** (la lumière normale de la pièce). Il ne faut donc pas cacher le capteur pendant la première seconde.
- **Filtre :** ensuite, le programme additionne toutes les lectures pendant 0,2 s (des milliers) et affiche leur **moyenne**, avec son **écart** avec la référence et « lumiere normale » ou « lumiere changee ». Les lampes DEL et les néons clignotent très vite : une seule lecture pourrait tomber dans un creux et donner une fausse alarme, alors que la moyenne efface ce clignotement. La boucle n'utilise jamais `sleep`.
- **Quoi faire :** ne rien faire, puis passer la main au-dessus du capteur (sans le toucher), puis coller le flash du téléphone sur le capteur.
- **Gestion d'erreur :** si la référence vaut 0 ou 4095, le programme affiche un avertissement (pièce trop sombre ou trop éclairée, ou capteur mal branché), puis il continue. Pendant notre essai, le capteur ne recevait pas de lumière au démarrage : la référence valait 0 et l'avertissement s'est bien affiché.

**Mesures du 6 décembre 2026**, avec le filtre (pièce éclairée par une lampe ordinaire) :

| Situation | Valeur affichée | Message |
|---|---|---|
| Lumière normale | 38 à 49 | lumiere normale |
| Main au-dessus, de loin (environ 20 cm) | environ 30 | lumiere normale |
| Main tout près (capteur caché) | 0 à 3 | lumiere normale |
| Flash du téléphone collé | 3800 à 4080 | **lumiere changee** |

**Effet du filtre :** sans filtre (premier essai, même pièce), la lumière normale variait de 39 à 59 d'une lecture à l'autre. Avec le filtre, elle reste entre 38 et 49 pendant tout l'essai, et elle change la plupart du temps de 3 au plus d'une mesure à la suivante.

**Seuil choisi : `SEUIL = 300`.** La lumière normale varie d'environ 10, alors que le flash fait monter la valeur d'environ 3800. Avec un seuil de 300, la variation normale reste loin en dessous (pas de fausse alarme), et une lumière forte le dépasse largement (elle est détectée). Ce seuil a été choisi d'après nos mesures à la maison ; il sera revérifié en classe, où la lumière est plus forte.

**Limite :** dans une pièce peu éclairée, une ombre ne peut pas être détectée. Vers le noir, l'écart le plus grand possible est égal à la valeur de la lumière normale (ici environ 41), bien en dessous du seuil. La fiche Keyestudio du TEMT6000 indique d'ailleurs qu'il réagit moins bien en faible lumière. Dans le projet, c'est donc une lumière qui s'allume (lampe, lampe de poche) qui déclenche le décompte.

### Test 5 — Composant nouveau : l'écran LCD 0802A

- **Fichiers :** `test_lcd.py`, avec le pilote `lcd_api.py` et `esp32_gpio_lcd.py` (voir « Bibliothèque externe »).
- **Ce qu'on doit voir :** la ligne 1 affiche `T:50 E:5` (temps et essais qui restent), et le temps baisse chaque seconde. La ligne 2 affiche l'exemple d'indice `3↑9↓5✓4↑` : chaque chiffre de l'essai est suivi de sa flèche (↑ : le bon chiffre est plus grand, ↓ : il est plus petit, ✓ : il est correct).
- **Résultat :** ✅ conforme, après le réglage du contraste au potentiomètre.

**Identification :** la carte de l'écran porte l'inscription « 0802A » (8 caractères × 2 lignes). Elle a 14 broches en 2 rangées de 7 et pas de module I2C : c'est un écran **parallèle**, avec un rétroéclairage bleu qui s'allume seul.

**Branchement** (les broches sont numérotées de 1 à 14 sur la carte de l'écran) :

| Broche de l'écran | Nom | Va à | Pourquoi |
|---|---|---|---|
| 1 | VSS | GND | Masse. |
| 2 | VDD | VBUS (5 V) | L'écran est alimenté en 5 V ; VBUS donne 5 V quand la carte est branchée en USB. |
| 3 | V0 | S du potentiomètre | Réglage du contraste (potentiomètre : + → 3V3, - → GND). |
| 4 | RS | D10 | 0 = commande, 1 = caractère. |
| 5 | R/W | GND | 0 = écriture : l'écran ne fait que recevoir, il n'envoie jamais 5 V vers la carte. |
| 6 | E | D11 | L'écran lit les données à chaque impulsion de E. |
| 7 à 10 | DB0 à DB3 | rien | Pas utilisées en mode 4 bits. |
| 11 à 14 | DB4 à DB7 | A4, A5, A6, A7 | Les données, envoyées en 2 morceaux de 4 bits. |

**Ce que nous avons appris dans la documentation :**

- **Mode 4 bits :** la fiche du HD44780 indique que DB0 à DB3 ne servent pas en mode 4 bits. Chaque caractère est envoyé en 2 morceaux sur DB4 à DB7, ce qui économise 4 fils.
- **Niveaux de tension :** avec une alimentation de 4,5 à 5,5 V, une entrée du HD44780 lit un 1 à partir de 2,2 V. Les 3,3 V de la carte suffisent donc pour commander l'écran.
- **Caractères personnalisés :** le HD44780 a une mémoire CGRAM de 64 octets, soit 8 caractères de 5 × 8 points. Avec `custom_char()`, nous y avons dessiné les flèches ↑ et ↓ et le ✓ de l'indice. Chaque caractère est une liste de 8 nombres, un par rangée de points (par exemple, `0x04` = `00100`).
- **Branchement et contraste :** l'exemple `esp32_gpio_lcd_test.py` de python_lcd montre le rôle des broches et le branchement du contraste avec un potentiomètre.

**Limite :** comme R/W est relié à GND, l'écran ne répond jamais. Le programme ne peut donc pas savoir si l'écran est débranché.

### Changements depuis le plan (livrable 1)

| Dans le plan | Maintenant | Pourquoi |
|---|---|---|
| Capteur magnétique analogique sur A1 | Capteur Hall **numérique** sur D9, testé au livrable 3 avec l'aimant | La fiche Keyestudio du capteur Hall indique une sortie numérique (marche/arrêt). |
| (pas prévu) | Capteur de lumière TEMT6000 **analogique** sur A1 | L'énoncé exige un capteur analogique. |
| Calibration du capteur magnétique | Calibration et filtre du capteur de lumière (référence = moyenne pendant 1 s ; moyenne de chaque période de 0,2 s) | Le capteur Hall donne seulement 0 ou 1 : il n'y a rien à calibrer. |
| Écran LCD 16 × 2 avec module I2C, sur A4 et A5 | Écran 0802A (8 × 2) parallèle, sur D10, D11 et A4 à A7 | C'est l'écran que nous avons reçu. Le plan prévoyait déjà ce cas (« 6 broches de plus »). |
| Indice `+`, `-` et `=` | Flèches ↑ et ↓ et ✓ dessinées dans la CGRAM, chacune à côté de son chiffre | Plus facile à lire, et ça tient dans 8 caractères. |
| Erreur « écran absent » détectée avec `i2c.scan()` | Impossible avec un écran parallèle (voir la limite ci-dessus) | Il n'y a pas de bus I2C. |

### Bibliothèque externe

- **python_lcd**, de Dave Hylands : <https://github.com/dhylands/python_lcd> (version du commit `7affb0b`).
- Fichiers utilisés **sans modification** : `lcd_api.py` et `esp32_gpio_lcd.py`.
- Licence MIT : voir [`LICENSE-python_lcd.txt`](LICENSE-python_lcd.txt).

## Livrable 3 — Changements depuis le livrable 2

| Avant | Maintenant | Pourquoi |
|---|---|---|
| Capteur de lumière TEMT6000 sur A1, 3e déclencheur | Retiré | Accepté par le prof le 9 décembre 2026. L'entrée analogique du projet est maintenant le potentiomètre du code (A0, lu avec l'ADC). |
| Indice ↑, ↓ et ✓ après un mauvais code | Plus d'indice : après un mauvais code, les cases se vident | Choix de l'équipe. |
| Attente de 60 s au démarrage | 15 s | Choix de l'équipe. La fiche Keyestudio du PIR demande d'attendre 5 à 10 s après l'allumage avant qu'il soit fiable : 15 s suffisent. |
| Le PIR déclenche dès qu'il passe à 1 | Il doit rester à 1 pendant 3,5 s de suite | Pendant nos tests, un tout petit geste suffisait à déclencher le décompte. Selon la fiche Keyestudio, après une seule détection, la sortie reste à 1 pendant 2,3 à 3 s : avec 3,5 s, une seule détection ne suffit pas, il faut un mouvement qui continue. |
| Capteur Hall à tester au livrable 3 | Testé avec un aimant de frigo : il détecte l'aimant posé contre le tube en verre | C'est un interrupteur à lame souple (reed) : l'aimant ferme le contact. |

### Gestion des erreurs et des situations anormales

| Situation | Ce que fait le système |
|---|---|
| Porte ouverte pendant l'attente (démarrage ou réarmement) | L'écran affiche `Porte` / `ouverte`, et l'attente recommence quand la porte se referme. On ne peut pas armer le système avec la porte ouverte. |
| Fil du capteur Hall coupé ou débranché | La résistance de tirage (`PULL_UP`) donne 1, comme une porte ouverte : le décompte se déclenche. Couper un fil ne peut pas faire taire l'alarme. |
| PIR débranché | La résistance de tirage (`PULL_DOWN`) donne 0, comme « pas de mouvement » : pas de fausse alarme, et la porte est encore surveillée. |
| Petit geste devant le PIR | Ignoré : le PIR doit rester à 1 pendant 3,5 s de suite. |
| Contact de la porte qui clignote (aimant faible ou mal placé) | Ignoré : la porte doit rester ouverte pendant 0,5 s de suite. |
| Bouton qui tremble quand on le tient | Ignoré : un appui compte seulement si le bouton était relâché depuis au moins 0,3 s. |
| Valeur du potentiomètre hors plage | Le chiffre est ramené entre 0 et 9 (`min` et `max`). |
| Délai dépassé (50 s sans le bon code) | L'alarme sonne. |
| Mauvais code | Bip grave et un essai de moins. Après 5 mauvais codes, l'alarme sonne. |
| Pilote de l'écran absent sur la carte | Message `ERREUR ecran` dans la console. L'alarme fonctionne sans écran (DEL RGB, petite DEL et buzzer). |
| Erreur inattendue pendant la boucle | Message `ERREUR` dans la console, `Erreur` à l'écran et son coupé, puis le système se réarme (10 s). Le programme ne plante pas et ne se désarme jamais. |
| Arrêt avec `Ctrl + C` | Le buzzer, les DEL et l'écran sont éteints un par un : si l'un échoue, les autres s'éteignent quand même. |

**Limites :** le programme ne peut pas savoir si l'écran est débranché (R/W est relié à GND, l'écran ne répond jamais). Un PIR débranché donne la même valeur que « pas de mouvement ».

## Utilisation de l'IA

- **Claude (Anthropic), dans Claude Code :** aide pour mettre en forme le plan du livrable 1 (diagrammes et tableaux), vérifier la correspondance avec l'énoncé et proposer une attribution des broches. L'équipe a choisi le projet, son fonctionnement et le matériel, puis elle a relu et validé chaque section.
- **Livrable 2, Claude (Anthropic), dans Claude Code :** j'ai utilisé Claude pour m'aider à écrire le code des tests, à les vérifier dans un simulateur, à choisir les broches de l'écran parallèle, à analyser les mesures et à rédiger cette section du README. J'ai fait moi-même les montages et les tests sur la vraie carte, j'ai mesuré les valeurs du capteur de lumière et j'ai choisi l'affichage de l'indice. Ensuite, j'ai relu et validé le code et le texte. — Wassim
- **Livrables 3 et 4, Claude (Anthropic), dans Claude Code :** Claude a écrit le programme principal `main.py` à partir de notre plan et l'a vérifié dans un simulateur. Pendant nos tests sur la vraie carte, il a lu la console pour nous aider à trouver les problèmes (un fil 3V3 mal placé, un bouton qui tremble, un PIR trop sensible) et il a corrigé le code. Il a aussi rédigé ce README, le schéma de câblage et un brouillon du journal de contribution. Nous avons fait les branchements et tous les tests sur la vraie carte, et nous avons choisi les changements (retrait du capteur de lumière avec l'accord du prof, retrait des indices, démarrage en 15 s). J'ai relu le code et le texte, et je peux expliquer chaque fonction. — Wassim

## Journal de contribution

Voir [`journal-contribution.md`](journal-contribution.md).

## Sources

Les liens ont été consultés entre le 6 et le 9 décembre 2026. Pour chaque source, on indique son utilité, l'endroit précis utilisé et ce qu'on en a tiré.

1. **Énoncé** « Épreuve finale – Système embarqué interactif », 420-314, automne 2026 (version du 18 novembre 2026).
   - **Utilité :** savoir exactement ce que le livrable 2 et le README doivent contenir.
   - Section 4, « Utilisation de l'intelligence artificielle » : le README doit contenir une section « Utilisation de l'IA » → section [Utilisation de l'IA](#utilisation-de-lia).
   - Section 6, « Livrables » : ce que demande le livrable 2 → tableau au début de la section Livrable 2.
   - Section 11, « Modalités de remise et intégrité » : toute bibliothèque externe doit être identifiée dans le README → [Bibliothèque externe](#bibliothèque-externe).
2. **Site du cours 420-314** : <https://cegepmv.github.io/420-314/>
   - **Utilité :** écrire le code avec les mêmes fonctions et le même style que dans le cours.
   - Chapitre 4, « Sortie digital » : <https://cegepmv.github.io/420-314/4-digitout/index.html> → `Pin(..., Pin.OUT)` et `value()` (test 1, la DEL).
   - Chapitre 5, « Entrée digital » : <https://cegepmv.github.io/420-314/5-digitio/index.html> → lecture d'une entrée numérique (test 3, le PIR).
   - Chapitre 6, « Sortie analogique » : <https://cegepmv.github.io/420-314/6-analogout/index.html> → `PWM`, `freq()` et `duty()` (test 2, le buzzer).
   - Chapitre 7, « Entrée analogique » : <https://cegepmv.github.io/420-314/7-analogin/index.html> → `ADC`, `atten(ADC.ATTN_11DB)` et `read()` (test 4, la lumière).
3. **Arduino**, *Nano ESP32 — Product Reference Manual* (ABX00083) : <https://docs.arduino.cc/resources/datasheets/ABX00083-datasheet.pdf>
   - **Utilité :** choisir les bonnes tensions (3V3 ou VBUS) pour ne pas abîmer la carte.
   - Section 11, « Power Options », p. 12 : la broche VBUS donne 5 V quand la carte est alimentée par USB → alimentation de l'écran (test 5).
   - Section 11.2, « Pin Voltage », p. 13 : toutes les broches fonctionnent en 3,3 V et ne doivent pas recevoir une tension plus haute → capteurs alimentés en 3V3 (tests 3 et 4) et R/W de l'écran sur GND (test 5).
4. **Hitachi**, *HD44780U (LCD-II) Dot Matrix Liquid Crystal Display Controller/Driver* : <https://www.sparkfun.com/datasheets/LCD/HD44780.pdf>
   - **Utilité :** comprendre comment fonctionne l'écran parallèle et le brancher sans danger pour la carte.
   - p. 1, « Features » : interface de 4 ou de 8 bits → mode 4 bits (test 5).
   - p. 2, « Features » : mémoire CGRAM de 64 × 8 bits → 8 caractères personnalisés, nos flèches de l'indice (test 5).
   - p. 8, « Pin Functions » : rôle de RS, R/W et E ; DB0 à DB3 ne servent pas en mode 4 bits → tableau du branchement de l'écran (test 5).
   - p. 51, « DC Characteristics » (VCC = 4,5 à 5,5 V) : une entrée lit un 1 à partir de 2,2 V → les 3,3 V de la carte suffisent (test 5).
5. **Dave Hylands**, *python_lcd* : <https://github.com/dhylands/python_lcd> (commit `7affb0b`, licence MIT)
   - **Utilité :** utiliser un pilote déjà testé au lieu de réécrire tout le protocole de l'écran.
   - `lcd_api.py` et `esp32_gpio_lcd.py` : le pilote de l'écran, utilisé sans modification (test 5).
   - `lcd_api.py`, fonction `custom_char()` : dessin des caractères personnalisés dans la CGRAM (test 5).
   - `lcd/esp32_gpio_lcd_test.py`, commentaires du début : rôle des broches 1 à 16 et branchement du contraste avec un potentiomètre de 10 kΩ (test 5).
6. **Vishay**, *TEMT6000X01 Ambient Light Sensor*, fiche technique : <https://www.vishay.com/docs/81579/temt6000.pdf>
   - **Utilité :** savoir quel type de capteur est le TEMT6000 et ce qu'il mesure.
   - p. 1 : le TEMT6000 est un phototransistor NPN au silicium, adapté à la sensibilité de l'œil humain → type de capteur (test 4).
7. **Keyestudio**, *TEMT6000 Ambient Light Sensor* (Ks0098) : <https://wiki.keyestudio.com/Ks0098_keyestudio_TEMT6000_Ambient_Light_Sensor>
   - **Utilité :** brancher le module correctement et connaître ses limites.
   - « Introduction » : le capteur réagit moins bien en faible lumière → limite du test 4.
   - « Connection Diagram » : la sortie est une tension analogique qui monte quand la lumière augmente ; on peut l'alimenter en 3,3 V, avec des valeurs plus basses → branchement sur 3V3 (test 4).
8. **Keyestudio**, *PIR Motion Sensor* (Ks0052) : <https://wiki.keyestudio.com/Ks0052_keyestudio_PIR_Motion_Sensor>
   - **Utilité :** brancher le PIR sans danger et comprendre pourquoi « plus de mouvement » arrive quelques secondes après.
   - « Parameters » : alimentation de 3,3 V à 18 V, sortie haute à 3 V, sortie qui reste à 1 environ 2,3 à 3 s → branchement sur 3V3 et message « plus de mouvement » quelques secondes après (test 3) ; confirmation du mouvement pendant 3,5 s (livrable 3).
   - « Introduction », « Special note » 5 : attendre 5 à 10 s après l'allumage avant de tester → attente de 15 s au démarrage (livrable 3).
   - « Parameters » : angle de détection de 100°, distance de 3 à 4 m → limite du champ du PIR ([Limites connues](#limites-connues)).
9. **Keyestudio**, *Hall Magnetic Sensor* (Ks0020) : <https://wiki.keyestudio.com/Ks0020_keyestudio_Hall_Magnetic_Sensor>
   - **Utilité :** savoir que ce capteur est numérique, ce qui a changé le plan.
   - « Introduction » : la sortie est numérique (marche/arrêt) → changement du plan, capteur Hall numérique ([Changements depuis le plan](#changements-depuis-le-plan-livrable-1)).
   - « Sample Code » : quand l'aimant est proche, la sortie S est à LOW (0) → `AIMANT_PROCHE = 0` dans `main.py` (livrable 3).
