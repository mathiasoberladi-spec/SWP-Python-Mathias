import pytest

from main import (erstelle_kartendeck, ziehe_hand, zaehle_symbole, ermittle_sortierte_raenge, ist_paar,
                  ist_zwei_paare, ist_drilling, ist_full_house, ist_poker, ist_flush, ist_strasse,
                  ist_royal_flush, bestimme_kombination, berechne_prozent, frage_anzahl_spiele)

FARBEN = ("Herz", "Karo", "Pik", "Kreuz")
SYMBOLE = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "König", "Ass")
KOMBINATIONEN = ("Royal Flush", "Straight Flush", "Poker", "Full House", "Flush",
                 "Straße", "Drilling", "Zwei Paare", "Paar", "High Card")


def bestimme(hand):
    return bestimme_kombination(hand, SYMBOLE, KOMBINATIONEN, 2, 3, 4, 2)


def test_kartendeck_hat_52_verschiedene_karten():
    deck = erstelle_kartendeck(FARBEN, SYMBOLE)
    assert len(deck) == 52
    assert len(set(deck)) == 52


def test_hand_hat_5_verschiedene_karten():
    deck = erstelle_kartendeck(FARBEN, SYMBOLE)
    hand = ziehe_hand(deck, 5)
    assert len(hand) == 5
    assert len(set(hand)) == 5


def test_ziehe_hand_veraendert_kartendeck_nicht():
    deck = erstelle_kartendeck(FARBEN, SYMBOLE)
    kopie = list(deck)
    ziehe_hand(deck, 5)
    assert deck == kopie


# Hilfsmethoden

def test_zaehle_symbole():
    hand = [("7", "Herz"), ("7", "Pik"), ("7", "Karo"), ("2", "Kreuz"), ("2", "Herz")]
    assert sorted(zaehle_symbole(hand)) == [2, 3]


def test_ermittle_sortierte_raenge():
    hand = [("9", "Pik"), ("Bube", "Herz"), ("10", "Karo"), ("Dame", "Kreuz"), ("8", "Herz")]
    assert ermittle_sortierte_raenge(hand, SYMBOLE) == [6, 7, 8, 9, 10]


# Einzelne Kombinationen

def test_ist_paar():
    assert ist_paar([("7", "Herz"), ("7", "Pik"), ("4", "Karo"), ("3", "Kreuz"), ("2", "Herz")], 2)
    assert not ist_paar([("7", "Herz"), ("8", "Pik"), ("4", "Karo"), ("3", "Kreuz"), ("2", "Herz")], 2)


def test_ist_zwei_paare():
    assert ist_zwei_paare([("7", "Herz"), ("7", "Pik"), ("3", "Karo"), ("3", "Kreuz"), ("2", "Herz")], 2, 2)
    assert not ist_zwei_paare([("7", "Herz"), ("7", "Pik"), ("4", "Karo"), ("3", "Kreuz"), ("2", "Herz")], 2, 2)


def test_ist_drilling():
    assert ist_drilling([("7", "Herz"), ("7", "Pik"), ("7", "Karo"), ("3", "Kreuz"), ("2", "Herz")], 3)


def test_ist_full_house():
    assert ist_full_house([("7", "Herz"), ("7", "Pik"), ("7", "Karo"), ("2", "Kreuz"), ("2", "Herz")], 3, 2)
    assert not ist_full_house([("7", "Herz"), ("7", "Pik"), ("7", "Karo"), ("3", "Kreuz"), ("2", "Herz")], 3, 2)


def test_ist_poker():
    assert ist_poker([("7", "Herz"), ("7", "Pik"), ("7", "Karo"), ("7", "Kreuz"), ("2", "Herz")], 4)


def test_ist_flush():
    assert ist_flush([("2", "Herz"), ("5", "Herz"), ("9", "Herz"), ("Bube", "Herz"), ("König", "Herz")])
    assert not ist_flush([("2", "Herz"), ("5", "Herz"), ("9", "Pik"), ("Bube", "Herz"), ("König", "Herz")])


def test_ist_strasse():
    assert ist_strasse([("6", "Herz"), ("7", "Pik"), ("8", "Karo"), ("9", "Kreuz"), ("10", "Herz")], SYMBOLE)
    assert not ist_strasse([("6", "Herz"), ("7", "Pik"), ("9", "Karo"), ("10", "Kreuz"), ("Bube", "Herz")], SYMBOLE)


def test_ist_strasse_mit_ass_als_eins():
    assert ist_strasse([("Ass", "Herz"), ("2", "Pik"), ("3", "Karo"), ("4", "Kreuz"), ("5", "Herz")], SYMBOLE)


def test_ist_royal_flush():
    royal = [("10", "Herz"), ("Bube", "Herz"), ("Dame", "Herz"), ("König", "Herz"), ("Ass", "Herz")]
    nur_straight_flush = [("9", "Herz"), ("10", "Herz"), ("Bube", "Herz"), ("Dame", "Herz"), ("König", "Herz")]
    assert ist_royal_flush(royal, SYMBOLE)
    assert not ist_royal_flush(nur_straight_flush, SYMBOLE)


# Auswertung

def test_bestimme_kombination_full_house_statt_paar():
    hand = [("7", "Herz"), ("7", "Pik"), ("7", "Karo"), ("2", "Kreuz"), ("2", "Herz")]
    assert bestimme(hand) == "Full House"


def test_bestimme_kombination_straight_flush_mit_ass_als_eins():
    hand = [("Ass", "Pik"), ("2", "Pik"), ("3", "Pik"), ("4", "Pik"), ("5", "Pik")]
    assert bestimme(hand) == "Straight Flush"


def test_bestimme_kombination_high_card():
    hand = [("König", "Herz"), ("Ass", "Pik"), ("2", "Karo"), ("3", "Kreuz"), ("4", "Herz")]
    assert bestimme(hand) == "High Card"

def test_berechne_prozent():
    assert berechne_prozent(25, 200, 100) == 12.5


# Eingabe
# monkeypatch ersetzt input(), damit der Test nicht auf eine Tastatureingabe wartet

def test_frage_anzahl_spiele_mit_zahl(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda frage: "500")
    assert frage_anzahl_spiele("Anzahl? ", 100000) == 500


def test_frage_anzahl_spiele_leere_eingabe_nimmt_standardwert(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda frage: "")
    assert frage_anzahl_spiele("Anzahl? ", 100000) == 100000


def test_frage_anzahl_spiele_null_loest_fehler_aus(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda frage: "0")
    with pytest.raises(ValueError):
        frage_anzahl_spiele("Anzahl? ", 100000)
