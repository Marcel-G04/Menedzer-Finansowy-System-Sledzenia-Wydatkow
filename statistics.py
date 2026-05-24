from file_handler import wczytaj_transakcje

# Funkcja do obliczenia sumy wydatków
def suma_wydatkow():
    """
    Sumuje wszystkie wydatki. Używa funkcji sum() i list comprehension.
    """
    transakcje = wczytaj_transakcje()
    wydatki = [t["kwota"] for t in transakcje if t["typ"] == "wydatek"]
    
    return sum(wydatki) if wydatki else 0

# Funkcja do obliczenia sumy przychodów
def suma_przychodow():
    """
    Sumuje wszystkie przychody.
    """
    transakcje = wczytaj_transakcje()
    przychody = [t["kwota"] for t in transakcje if t["typ"] == "przychód"]
    
    return sum(przychody) if przychody else 0

# Funkcja do obliczenia salda
def oblicz_saldo():
    """
    Zwraca bilans (przychody - wydatki).
    """
    return suma_przychodow() - suma_wydatkow()

# Funkcja do pobrania średniej wydatków
def srednia_wydatkow():
    """
    Oblicza średnią wartość wydatków. Zwraca 0 jeśli brak wydatków.
    """
    transakcje = wczytaj_transakcje()
    wydatki = [t["kwota"] for t in transakcje if t["typ"] == "wydatek"]
    
    if not wydatki:
        return 0
    
    return round(sum(wydatki) / len(wydatki), 2)

# Funkcja do znalezienia największego wydatku
def max_wydatek():
    """
    Zwraca największy wydatek lub None jeśli brak wydatków.
    """
    transakcje = wczytaj_transakcje()
    wydatki = [t for t in transakcje if t["typ"] == "wydatek"]
    
    if not wydatki:
        return None
    
    # max() zwraca słownik z największą wartością kwoty
    return max(wydatki, key=lambda x: x["kwota"])

# Funkcja do znalezienia najmniejszego wydatku
def min_wydatek():
    """
    Zwraca najmniejszy wydatek lub None jeśli brak wydatków.
    """
    transakcje = wczytaj_transakcje()
    wydatki = [t for t in transakcje if t["typ"] == "wydatek"]
    
    if not wydatki:
        return None
    
    return min(wydatki, key=lambda x: x["kwota"])

# Funkcja do sumowania wydatków po kategoriach
def wydatki_po_kategoriach():
    """
    Zwraca słownik z sumami wydatków dla każdej kategorii.
    Przydatne do analizy na jakie rzeczy wydajemy najwięcej.
    """
    transakcje = wczytaj_transakcje()
    wydatki = [t for t in transakcje if t["typ"] == "wydatek"]
    
    kategorie = {}
    for t in wydatki:
        kategoria = t["kategoria"]
        if kategoria not in kategorie:
            kategorie[kategoria] = 0
        kategorie[kategoria] += t["kwota"]
    
    return kategorie

# Funkcja do liczenia transakcji
def liczba_transakcji():
    """
    Zwraca łączną liczbę transakcji.
    """
    transakcje = wczytaj_transakcje()
    return len(transakcje)

# Funkcja do wygenerowania raportu
def generuj_raport():
    """
    Zwraca sformatowany raport ze wszystkimi najważniejszymi statystykami.
    """
    raport = ""
    raport += f"{'='*50}\n"
    raport += f"📊 RAPORT FINANSOWY\n"
    raport += f"{'='*50}\n"
    raport += f"💰 Przychody: {suma_przychodow():.2f}zł\n"
    raport += f"💸 Wydatki: {suma_wydatkow():.2f}zł\n"
    raport += f"📈 Saldo: {oblicz_saldo():.2f}zł\n"
    raport += f"📉 Średnia wydatku: {srednia_wydatkow():.2f}zł\n"
    raport += f"📊 Liczba transakcji: {liczba_transakcji()}\n"
    raport += f"{'='*50}\n"
    
    max_w = max_wydatek()
    if max_w:
        raport += f"🔴 Największy wydatek: {max_w['kwota']}zł ({max_w['kategoria']})\n"
    
    min_w = min_wydatek()
    if min_w:
        raport += f"🟢 Najmniejszy wydatek: {min_w['kwota']}zł ({min_w['kategoria']})\n"
    
    raport += f"{'='*50}\n"
    
    kategorie = wydatki_po_kategoriach()
    if kategorie:
        raport += "Wydatki po kategoriach:\n"
        for k, v in sorted(kategorie.items(), key=lambda x: x[1], reverse=True):
            raport += f"  • {k}: {v:.2f}zł\n"
    
    return raport
