import json
import os
from datetime import datetime
import csv

PLIK_DANE = "transakcje.json"

# Funkcja do wczytywania transakcji z pliku
def wczytaj_transakcje():
    """
    Wczytuje transakcje z pliku JSON. Jeśli plik nie istnieje, zwraca pustą listę.
    """
    if os.path.exists(PLIK_DANE):
        try:
            with open(PLIK_DANE, 'r', encoding='utf-8') as plik:
                dane = json.load(plik)
                return dane
        except json.JSONDecodeError:
            print("Błąd przy odczytywaniu pliku - plik uszkodzony")
            return []
    return []

# Funkcja do zapisywania transakcji do pliku
def zapisz_transakcje(transakcje):
    """
    Zapisuje transakcje do pliku JSON. Używa indentation dla czytelności.
    """
    try:
        with open(PLIK_DANE, 'w', encoding='utf-8') as plik:
            json.dump(transakcje, plik, indent=2, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"Błąd przy zapisywaniu pliku: {e}")
        return False

# Funkcja do tworzenia nowej transakcji
def utworz_transakcje(typ, kategoria, kwota, opis):
    """
    Tworzy nową transakcję ze standardowymi informacjami.
    Zwraca słownik z danymi transakcji.
    """
    transakcja = {
        "id": None,  # ID zostanie przyznane w main.py
        "typ": typ,  # "przychód" lub "wydatek"
        "kategoria": kategoria,
        "kwota": kwota,
        "opis": opis,
        "data": datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    }
    return transakcja

# Funkcje eksportu

def eksportuj_do_csv(nazwa_pliku="transakcje.csv"):
    """
    Eksportuje wszystkie transakcje do pliku CSV.
    """
    transakcje = wczytaj_transakcje()
    
    if not transakcje:
        return False, "Brak transakcji do eksportu"
    
    try:
        with open(nazwa_pliku, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['ID', 'Typ', 'Kategoria', 'Kwota', 'Opis', 'Data']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for t in transakcje:
                writer.writerow({
                    'ID': t['id'],
                    'Typ': t['typ'],
                    'Kategoria': t['kategoria'],
                    'Kwota': t['kwota'],
                    'Opis': t['opis'],
                    'Data': t['data']
                })
        
        return True, f"✅ Eksportowano do {nazwa_pliku}"
    except IOError as e:
        return False, f"❌ Błąd eksportu: {e}"

def eksportuj_do_json(nazwa_pliku="transakcje_export.json"):
    """
    Eksportuje wszystkie transakcje do pliku JSON.
    """
    transakcje = wczytaj_transakcje()
    
    if not transakcje:
        return False, "Brak transakcji do eksportu"
    
    try:
        with open(nazwa_pliku, 'w', encoding='utf-8') as jsonfile:
            json.dump(transakcje, jsonfile, indent=2, ensure_ascii=False)
        
        return True, f"✅ Eksportowano do {nazwa_pliku}"
    except IOError as e:
        return False, f"❌ Błąd eksportu: {e}"

def eksportuj_transakcje(id_transakcji, nazwa_pliku=None):
    """
    Eksportuje konkretną transakcję do pliku JSON.
    """
    transakcje = wczytaj_transakcje()
    
    # Szukamy transakcji
    transakcja = None
    for t in transakcje:
        if int(t.get("id", -1)) == int(id_transakcji):
            transakcja = t
            break
    
    if not transakcja:
        return False, f"❌ Transakcja #{id_transakcji} nie znaleziona"
    
    if not nazwa_pliku:
        nazwa_pliku = f"transakcja_{id_transakcji}.json"
    
    try:
        with open(nazwa_pliku, 'w', encoding='utf-8') as jsonfile:
            json.dump(transakcja, jsonfile, indent=2, ensure_ascii=False)
        
        return True, f"✅ Eksportowano transakcję #{id_transakcji} do {nazwa_pliku}"
    except IOError as e:
        return False, f"❌ Błąd eksportu: {e}"
