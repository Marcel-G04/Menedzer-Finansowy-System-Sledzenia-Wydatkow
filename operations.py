from file_handler import wczytaj_transakcje, zapisz_transakcje, utworz_transakcje

# Funkcja do dodawania nowej transakcji
def dodaj_transakcje(typ, kategoria, kwota, opis):
    """
    Dodaje nową transakcję do listy i zapisuje do pliku.
    """
    transakcje = wczytaj_transakcje()
    
    # Przydzielamy ID - bierzemy maksymalny istniejący ID i dodajemy 1
    nowe_id = max([t.get("id", 0) for t in transakcje], default=0) + 1
    
    nowa_transakcja = utworz_transakcje(typ, kategoria, kwota, opis)
    nowa_transakcja["id"] = nowe_id
    
    transakcje.append(nowa_transakcja)
    zapisz_transakcje(transakcje)
    
    return f"✅ Dodano transakcję #{nowe_id}"

# Funkcja do wyświetlania wszystkich transakcji
def wyswietl_wszystkie():
    """
    Zwraca listę wszystkich transakcji sformatowaną dla GUI.
    """
    transakcje = wczytaj_transakcje()
    
    if not transakcje:
        return "Brak transakcji"
    
    tekst = ""
    for t in transakcje:
        tekst += f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']} | {t['data']}\n"
    
    return tekst

# Funkcja do usuwania transakcji
def usun_transakcje(id_transakcji):
    """
    Usuwa transakcję o podanym ID. Zwraca komunikat o wyniku operacji.
    """
    transakcje = wczytaj_transakcje()
    
    # Konwertujemy ID na integer na wypadek, gdyby był stringiem
    id_transakcji = int(id_transakcji)
    
    # Szukamy transakcji o danym ID
    for i, t in enumerate(transakcje):
        # Konwertujemy ID z transakcji aby porównanie działało niezależnie od typu
        if int(t.get("id", -1)) == id_transakcji:
            transakcje.pop(i)
            zapisz_transakcje(transakcje)
            return f"✅ Usunięto transakcję #{id_transakcji}"
    
    return "❌ Transakcja nie znaleziona"

# Funkcja do edycji transakcji
def edytuj_transakcje(id_transakcji, typ=None, kategoria=None, kwota=None, opis=None):
    """
    Edytuje istniejącą transakcję. Tylko podane pola zostaną zmienione.
    """
    transakcje = wczytaj_transakcje()
    
    # Konwertujemy ID na integer
    id_transakcji = int(id_transakcji)
    
    for t in transakcje:
        if int(t.get("id", -1)) == id_transakcji:
            if typ:
                t["typ"] = typ
            if kategoria:
                t["kategoria"] = kategoria
            if kwota:
                t["kwota"] = kwota
            if opis:
                t["opis"] = opis
            
            zapisz_transakcje(transakcje)
            return f"✅ Zaktualizowano transakcję #{id_transakcji}"
    
    return "❌ Transakcja nie znaleziona"

# Funkcja do pobierania konkretnej transakcji
def pobierz_transakcje(id_transakcji):
    """
    Zwraca słownik z danymi konkretnej transakcji lub None.
    """
    transakcje = wczytaj_transakcje()
    
    # Konwertujemy ID na integer
    id_transakcji = int(id_transakcji)
    
    for t in transakcje:
        if int(t.get("id", -1)) == id_transakcji:
            return t
    
    return None

# Funkcja do filtrowania transakcji po typie
def filtruj_po_typie(typ):
    """
    Zwraca listę transakcji danego typu (przychód lub wydatek).
    """
    transakcje = wczytaj_transakcje()
    
    # Filtrujemy przy użyciu list comprehension
    przefiltrowane = [t for t in transakcje if t["typ"] == typ]
    
    return przefiltrowane

# Funkcja do filtrowania po kategorii
def filtruj_po_kategorii(kategoria):
    """
    Zwraca listę transakcji danej kategorii.
    """
    transakcje = wczytaj_transakcje()
    przefiltrowane = [t for t in transakcje if t["kategoria"] == kategoria]
    
    return przefiltrowane
