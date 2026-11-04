import random

FARBEN = ("Herz", "Karo", "Pik", "Kreuz")
SYMBOLE = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "König", "Ass")
ANZAHL_KARTEN_PRO_HAND = 5
ANZAHL_SPIELE = 100000
PROZENT = 100
NACHKOMMASTELLEN = 4

ANZAHL_PAAR = 2
ANZAHL_DRILLING = 3
ANZAHL_POKER = 4
ANZAHL_PAARE_BEI_ZWEI_PAAREN = 2

STRASSE_MIT_ASS_ALS_EINS = [0, 1, 2, 3, 12]
NIEDRIGSTE_KARTE_ROYAL_FLUSH = "10"

ERWARTETE_PROZENTE = {"Royal Flush": 0.000154, "Straight Flush": 0.00139, "Poker": 0.0240, "Full House": 0.1441,
                      "Flush": 0.1965, "Straße": 0.3925, "Drilling": 2.1128, "Zwei Paare": 4.7539, "Paar": 42.2569,
                      "Höchste Karte": 50.1177,
}

def erstelle_kartendeck():
    return [(symbol, farbe) for farbe in FARBEN for symbol in SYMBOLE]

def ziehe_hand():
    deck = erstelle_kartendeck()
    bereich = len(deck)

    for durchlauf in range(ANZAHL_KARTEN_PRO_HAND):
        index = random.randrange(bereich)
        bereich = bereich - 1
        deck[index], deck[bereich] = deck[bereich], deck[index]

    return deck[bereich:]

def gib_hand_aus(hand):
    print("Hand:", hand)

def zaehle_symbole(hand):
    anzahl_pro_symbol = {}
    for karte in hand:
        symbol = karte[0]
        if symbol in anzahl_pro_symbol:
            anzahl_pro_symbol[symbol] += 1
        else:
            anzahl_pro_symbol[symbol] = 1
    return list(anzahl_pro_symbol.values())

def ermittle_sortierte_raenge(hand):
    raenge = []
    for karte in hand:
        raenge.append(SYMBOLE.index(karte[0]))
    return sorted(raenge)

def ist_paar(hand):
    return ANZAHL_PAAR in zaehle_symbole(hand)

def ist_zwei_paare(hand):
    return zaehle_symbole(hand).count(ANZAHL_PAAR) == ANZAHL_PAARE_BEI_ZWEI_PAAREN

def ist_drilling(hand):
    return ANZAHL_DRILLING in zaehle_symbole(hand)

def ist_full_house(hand):
    return ist_drilling(hand) and ist_paar(hand)

def ist_poker(hand):
    return ANZAHL_POKER in zaehle_symbole(hand)

def ist_flush(hand):
    erste_farbe = hand[0][1]
    for karte in hand:
        if karte[1] != erste_farbe:
            return False
    return True

def ist_strasse(hand):
    raenge = ermittle_sortierte_raenge(hand)
    if raenge == STRASSE_MIT_ASS_ALS_EINS:
        return True

    for i in range(len(raenge) - 1):
        if raenge[i + 1] != raenge[i] + 1:
            return False
    return True

def ist_straight_flush(hand):
    return ist_strasse(hand) and ist_flush(hand)

def ist_royal_flush(hand):
    niedrigster_rang = ermittle_sortierte_raenge(hand)[0]
    return ist_straight_flush(hand) and niedrigster_rang == SYMBOLE.index(NIEDRIGSTE_KARTE_ROYAL_FLUSH)

def bestimme_kombination(hand):
    if ist_royal_flush(hand):
        return "Royal Flush"
    if ist_straight_flush(hand):
        return "Straight Flush"
    if ist_poker(hand):
        return "Poker"
    if ist_full_house(hand):
        return "Full House"
    if ist_flush(hand):
        return "Flush"
    if ist_strasse(hand):
        return "Straße"
    if ist_drilling(hand):
        return "Drilling"
    if ist_zwei_paare(hand):
        return "Zwei Paare"
    if ist_paar(hand):
        return "Paar"
    return "High Card"

def erstelle_leere_statistik():
    statistik = {}
    for kombination in ERWARTETE_PROZENTE:
        statistik[kombination] = 0
    return statistik

def aktualisiere_statistik(statistik, kombination):
    statistik[kombination] += 1

def spiele_viele_spiele(anzahl_spiele):
    statistik = erstelle_leere_statistik()
    for spiel_nummer in range(anzahl_spiele):
        aktualisiere_statistik(statistik, bestimme_kombination(ziehe_hand()))
    return statistik

def berechne_prozent(anzahl, gesamt):
    return anzahl / gesamt * PROZENT

def gib_statistik_aus(statistik, anzahl_spiele):
    print("Ergebnis nach", anzahl_spiele, "Spielen:")
    for kombination, anzahl in statistik.items():
        simuliert = round(berechne_prozent(anzahl, anzahl_spiele), NACHKOMMASTELLEN)
        erwartet = ERWARTETE_PROZENTE[kombination]
        print(kombination, ":", anzahl, "Mal =", simuliert, "% (richtig:", erwartet, "%)")

def main():
    hand = ziehe_hand()
    gib_hand_aus(hand)
    print("Kombination:", bestimme_kombination(hand))
    print()

    statistik = spiele_viele_spiele(ANZAHL_SPIELE)
    gib_statistik_aus(statistik, ANZAHL_SPIELE)

if __name__ == "__main__":
    main()
