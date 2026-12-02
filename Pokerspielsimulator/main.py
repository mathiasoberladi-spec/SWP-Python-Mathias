import random
import sys

def erstelle_kartendeck(farben: tuple[str, ...], symbole: tuple[str, ...]) -> list[tuple[str, str]]:
    return [(symbol, farbe) for farbe in farben for symbol in symbole]

def ziehe_hand(kartendeck: list[tuple[str, str]], anzahl_karten: int) -> list[tuple[str, str]]:
    deck = list(kartendeck)
    bereich = len(deck)

    for durchlauf in range(anzahl_karten):
        index = random.randrange(bereich)
        bereich = bereich - 1
        deck[index], deck[bereich] = deck[bereich], deck[index]

    return deck[bereich:]

def gib_hand_aus(hand: list[tuple[str, str]]) -> None:
    print(f"Hand: {hand}")

def zaehle_symbole(hand: list[tuple[str, str]]) -> list[int]:
    anzahl_pro_symbol = {}
    for karte in hand:
        symbol = karte[0]
        if symbol in anzahl_pro_symbol:
            anzahl_pro_symbol[symbol] += 1
        else:
            anzahl_pro_symbol[symbol] = 1
    return list(anzahl_pro_symbol.values())

def ermittle_sortierte_raenge(hand: list[tuple[str, str]], symbole: tuple[str, ...]) -> list[int]:
    raenge = []
    for karte in hand:
        raenge.append(symbole.index(karte[0]))
    return sorted(raenge)

def ist_paar(hand: list[tuple[str, str]], anzahl_paar: int) -> bool:
    return anzahl_paar in zaehle_symbole(hand)

def ist_zwei_paare(hand: list[tuple[str, str]], anzahl_paar: int, anzahl_paare_bei_zwei_paaren: int) -> bool:
    return zaehle_symbole(hand).count(anzahl_paar) == anzahl_paare_bei_zwei_paaren

def ist_drilling(hand: list[tuple[str, str]], anzahl_drilling: int) -> bool:
    return anzahl_drilling in zaehle_symbole(hand)

def ist_full_house(hand: list[tuple[str, str]], anzahl_drilling: int, anzahl_paar: int) -> bool:
    return ist_drilling(hand, anzahl_drilling) and ist_paar(hand, anzahl_paar)

def ist_poker(hand: list[tuple[str, str]], anzahl_poker: int) -> bool:
    return anzahl_poker in zaehle_symbole(hand)

def ist_flush(hand: list[tuple[str, str]]) -> bool:
    erste_farbe = hand[0][1]
    for karte in hand:
        if karte[1] != erste_farbe:
            return False
    return True

def ist_strasse(hand: list[tuple[str, str]], symbole: tuple[str, ...]) -> bool:
    raenge = ermittle_sortierte_raenge(hand, symbole)

    rang_ass = len(symbole) - 1
    strasse_mit_ass_als_eins = list(range(len(hand) - 1)) + [rang_ass]
    if raenge == strasse_mit_ass_als_eins:
        return True

    for i in range(len(raenge) - 1):
        if raenge[i + 1] != raenge[i] + 1:
            return False
    return True

def ist_straight_flush(hand: list[tuple[str, str]], symbole: tuple[str, ...]) -> bool:
    return ist_strasse(hand, symbole) and ist_flush(hand)

def ist_royal_flush(hand: list[tuple[str, str]], symbole: tuple[str, ...]) -> bool:
    niedrigster_rang = ermittle_sortierte_raenge(hand, symbole)[0]
    return ist_straight_flush(hand, symbole) and niedrigster_rang == len(symbole) - len(hand)

def bestimme_kombination(hand: list[tuple[str, str]], symbole: tuple[str, ...], kombinationen: tuple[str, ...],
                         anzahl_paar: int, anzahl_drilling: int, anzahl_poker: int,
                         anzahl_paare_bei_zwei_paaren: int) -> str:
    (royal_flush, straight_flush, poker, full_house, flush,
     strasse, drilling, zwei_paare, paar, high_card) = kombinationen

    if ist_royal_flush(hand, symbole):
        return royal_flush
    if ist_straight_flush(hand, symbole):
        return straight_flush
    if ist_poker(hand, anzahl_poker):
        return poker
    if ist_full_house(hand, anzahl_drilling, anzahl_paar):
        return full_house
    if ist_flush(hand):
        return flush
    if ist_strasse(hand, symbole):
        return strasse
    if ist_drilling(hand, anzahl_drilling):
        return drilling
    if ist_zwei_paare(hand, anzahl_paar, anzahl_paare_bei_zwei_paaren):
        return zwei_paare
    if ist_paar(hand, anzahl_paar):
        return paar
    return high_card

def erstelle_leere_statistik(kombinationen: tuple[str, ...]) -> dict[str, int]:
    statistik = {}
    for kombination in kombinationen:
        statistik[kombination] = 0
    return statistik

def aktualisiere_statistik(statistik: dict[str, int], kombination: str) -> None:
    statistik[kombination] += 1

def spiele_viele_spiele(anzahl_spiele: int, kartendeck: list[tuple[str, str]], anzahl_karten: int,
                        symbole: tuple[str, ...], kombinationen: tuple[str, ...],
                        anzahl_paar: int, anzahl_drilling: int, anzahl_poker: int,
                        anzahl_paare_bei_zwei_paaren: int) -> dict[str, int]:
    statistik = erstelle_leere_statistik(kombinationen)
    for spiel_nummer in range(anzahl_spiele):
        hand = ziehe_hand(kartendeck, anzahl_karten)
        kombination = bestimme_kombination(hand, symbole, kombinationen, anzahl_paar, anzahl_drilling,
                                           anzahl_poker, anzahl_paare_bei_zwei_paaren)
        aktualisiere_statistik(statistik, kombination)
    return statistik

def berechne_prozent(anzahl: int, gesamt: int, prozent: int) -> float:
    return anzahl / gesamt * prozent

def frage_anzahl_spiele(frage: str, standard_anzahl: int) -> int:
    eingabe = input(frage)

    # a) neuer Fehler, aber behebbar
    if eingabe == "":
        return standard_anzahl

    # Keine Zahl -> int() löst einen ValueError aus, der zu main() hochblubbert
    anzahl = int(eingabe)

    # c) neuer Fehler, aber nicht behebbar (wird weitergeleitet)
    if anzahl <= 0:
        raise ValueError("Die Anzahl der Spiele muss größer als 0 sein.")

    return anzahl

def gib_statistik_aus(statistik: dict[str, int], anzahl_spiele: int, erwartete_prozente: dict[str, float],
                      prozent: int, nachkommastellen: int) -> None:
    print(f"Ergebnis nach {anzahl_spiele} Spielen:")
    for kombination, anzahl in statistik.items():
        simuliert = berechne_prozent(anzahl, anzahl_spiele, prozent)
        erwartet = erwartete_prozente[kombination]
        print(f"{kombination}: {anzahl} Mal = {simuliert:.{nachkommastellen}f} % "
              f"(richtig: {erwartet:.{nachkommastellen}f} %)")

def main() -> None:
    farben = ("Herz", "Karo", "Pik", "Kreuz")
    symbole = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "König", "Ass")
    anzahl_karten_pro_hand = 5
    prozent = 100
    nachkommastellen = 2
    standard_anzahl_spiele = 100000

    anzahl_paar = 2
    anzahl_drilling = 3
    anzahl_poker = 4
    anzahl_paare_bei_zwei_paaren = 2

    erwartete_prozente = {"Royal Flush": 0.000154, "Straight Flush": 0.00139, "Poker": 0.0240, "Full House": 0.1441,
                          "Flush": 0.1965, "Straße": 0.3925, "Drilling": 2.1128, "Zwei Paare": 4.7539,
                          "Paar": 42.2569, "High Card": 50.1177}
    kombinationen = tuple(erwartete_prozente)

    kartendeck = erstelle_kartendeck(farben, symbole)

    hand = ziehe_hand(kartendeck, anzahl_karten_pro_hand)
    gib_hand_aus(hand)
    kombination = bestimme_kombination(hand, symbole, kombinationen, anzahl_paar, anzahl_drilling,
                                       anzahl_poker, anzahl_paare_bei_zwei_paaren)
    print(f"Kombination: {kombination}")


    bewertung = ("Glückwunsch, du hast eine Kombination!", "Leider nur High Card.")[kombination == "High Card"]
    print(bewertung)
    print()

    # b) hochgeblubberter Fehler, aber behebbar
    while True:
        try:
            anzahl_spiele = frage_anzahl_spiele(
                f"Wie viele Spiele sollen simuliert werden? (Enter = {standard_anzahl_spiele}) ",
                standard_anzahl_spiele)
            break
        except ValueError as error:
            print(f"Ungültige Eingabe: {error}")

    statistik = spiele_viele_spiele(anzahl_spiele, kartendeck, anzahl_karten_pro_hand, symbole, kombinationen,
                                    anzahl_paar, anzahl_drilling, anzahl_poker, anzahl_paare_bei_zwei_paaren)
    gib_statistik_aus(statistik, anzahl_spiele, erwartete_prozente, prozent, nachkommastellen)

# d) nicht behebbare Fehler, wird ganz oben abgefangen, so dass es mit einem Fehlercode endet
if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Unerwarteter Fehler: {error}")
        sys.exit(1)
