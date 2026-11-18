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
                      "High Card": 50.1177,
}

def erstelle_kartendeck() -> list[tuple[str, str]]:
    return [(symbol, farbe) for farbe in FARBEN for symbol in SYMBOLE]

def ziehe_hand() -> list[tuple[str, str]]:
    deck = erstelle_kartendeck()
    bereich = len(deck)

    for durchlauf in range(ANZAHL_KARTEN_PRO_HAND):
        index = random.randrange(bereich)
        bereich = bereich - 1
        deck[index], deck[bereich] = deck[bereich], deck[index]

    return deck[bereich:]

def gib_hand_aus(hand: list[tuple[str, str]]) -> None:
    print("Hand:", hand)

def zaehle_symbole(hand: list[tuple[str, str]]) -> list[int]:
    anzahl_pro_symbol = {}
    for karte in hand:
        symbol = karte[0]
        if symbol in anzahl_pro_symbol:
            anzahl_pro_symbol[symbol] += 1
        else:
            anzahl_pro_symbol[symbol] = 1
    return list(anzahl_pro_symbol.values())

def ermittle_sortierte_raenge(hand: list[tuple[str, str]]) -> list[int]:
    raenge = []
    for karte in hand:
        raenge.append(SYMBOLE.index(karte[0]))
    return sorted(raenge)

def ist_paar(hand: list[tuple[str, str]]) -> bool:
    return ANZAHL_PAAR in zaehle_symbole(hand)

def ist_zwei_paare(hand: list[tuple[str, str]]) -> bool:
    return zaehle_symbole(hand).count(ANZAHL_PAAR) == ANZAHL_PAARE_BEI_ZWEI_PAAREN

def ist_drilling(hand: list[tuple[str, str]]) -> bool:
    return ANZAHL_DRILLING in zaehle_symbole(hand)

def ist_full_house(hand: list[tuple[str, str]]) -> bool:
    return ist_drilling(hand) and ist_paar(hand)

def ist_poker(hand: list[tuple[str, str]]) -> bool:
    return ANZAHL_POKER in zaehle_symbole(hand)

def ist_flush(hand: list[tuple[str, str]]) -> bool:
    erste_farbe = hand[0][1]
    for karte in hand:
        if karte[1] != erste_farbe:
            return False
    return True

def ist_strasse(hand: list[tuple[str, str]]) -> bool:
    raenge = ermittle_sortierte_raenge(hand)
    if raenge == STRASSE_MIT_ASS_ALS_EINS:
        return True

    for i in range(len(raenge) - 1):
        if raenge[i + 1] != raenge[i] + 1:
            return False
    return True

def ist_straight_flush(hand: list[tuple[str, str]]) -> bool:
    return ist_strasse(hand) and ist_flush(hand)

def ist_royal_flush(hand: list[tuple[str, str]]) -> bool:
    niedrigster_rang = ermittle_sortierte_raenge(hand)[0]
    return ist_straight_flush(hand) and niedrigster_rang == SYMBOLE.index(NIEDRIGSTE_KARTE_ROYAL_FLUSH)

def bestimme_kombination(hand: list[tuple[str, str]]) -> str:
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

def erstelle_leere_statistik() -> dict[str, int]:
    statistik = {}
    for kombination in ERWARTETE_PROZENTE:
        statistik[kombination] = 0
    return statistik

def aktualisiere_statistik(statistik: dict[str, int], kombination: str) -> None:
    statistik[kombination] += 1

def spiele_viele_spiele(anzahl_spiele: int) -> dict[str, int]:
    statistik = erstelle_leere_statistik()
    for spiel_nummer in range(anzahl_spiele):
        aktualisiere_statistik(statistik, bestimme_kombination(ziehe_hand()))
    return statistik

def berechne_prozent(anzahl: int, gesamt: int) -> float:
    return anzahl / gesamt * PROZENT

def gib_statistik_aus(statistik: dict[str, int], anzahl_spiele: int) -> None:
    print("Ergebnis nach", anzahl_spiele, "Spielen:")
    for kombination, anzahl in statistik.items():
        simuliert = round(berechne_prozent(anzahl, anzahl_spiele), NACHKOMMASTELLEN)
        erwartet = ERWARTETE_PROZENTE[kombination]
        print(kombination, ":", anzahl, "Mal =", simuliert, "% (richtig:", erwartet, "%)")

def main() -> None:
    hand = ziehe_hand()
    gib_hand_aus(hand)
    print("Kombination:", bestimme_kombination(hand))
    print()

    statistik = spiele_viele_spiele(ANZAHL_SPIELE)
    gib_statistik_aus(statistik, ANZAHL_SPIELE)

if __name__ == "__main__":
    main()
