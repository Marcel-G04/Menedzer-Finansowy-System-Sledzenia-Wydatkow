# 💰 Menedżer Finansowy - System Śledzenia Wydatków

## 📋 Opis Projektu

To aplikacja desktopowa do zarządzania finansami osobistymi. Pozwala na:
- ➕ Dodawanie wydatków i przychodów
- ✏️ Edytowanie istniejących transakcji
- 📊 Przeglądanie wszystkich transakcji
- 📉 Filtrowanie po typie (wydatki/przychody)
- 🔍 Szukanie po kategoriach
- 🗑️ Usuwanie transakcji
- 💾 Eksport danych (CSV, JSON, raport)
- 📈 Generowanie raportów finansowych
- 🔄 Automatyczny zapis danych do pliku JSON

## 📁 Struktura Projektu

```
projekt_zaliczeniowy/
├── main.py              # Aplikacja GUI (Tkinter)
├── operations.py        # Funkcje CRUD (dodaj, edytuj, usuń, filtruj)
├── statistics.py        # Funkcje statystyczne (raporty, obliczenia)
├── file_handler.py      # Obsługa zapisu/odczytu danych (JSON)
└── transakcje.json      # Plik z danymi (tworzony automatycznie)
```

## 🚀 Uruchomienie

```bash
python main.py
```

## ✨ Funkcjonalności

### 1. **Dodawanie Transakcji**
- Typ: Wydatek lub Przychód
- Kategoria: np. "Jedzenie", "Transport", "Rozrywka"
- Kwota: Dowolna liczba
- Opis: Dodatkowe informacje
- Data: Automatyczna (czas dodania)

### 2. **Edycja Transakcji**
- Wybierz transakcję z listy
- Zmień dowolne pole
- Zapisz zmiany

### 3. **Przeglądanie Transakcji**
Wszystkie transakcje wyświetlane w formacie:
```
[ID] TYP | KATEGORIA | KWOTA | OPIS | DATA
```

### 4. **Filtrowanie i Wyszukiwanie**
- Wyświetl tylko wydatki
- Wyświetl tylko przychody
- Wyszukaj po kategorii
- Odśwież listę
- Pokaż wszystkie transakcje

### 5. **Raport Finansowy**
Zawiera:
- Suma przychodów
- Suma wydatków
- Saldo (przychody - wydatki)
- Średnia wartość wydatku
- Największy i najmniejszy wydatek
- Wydatki po kategoriach

### 6. **Usuwanie Transakcji**
- Zaznacz transakcję z listy
- Potwierdź operację

### 7. **Eksport Danych** (4 opcje)
- **Wszystkie transakcje (CSV)** - do arkuszy kalkulacyjnych
- **Wszystkie transakcje (JSON)** - backup lub wymiana danych
- **Wybrana transakcja (JSON)** - eksport pojedynczej transakcji
- **Raport finansowy (TXT)** - raport do wydruku

## 🎨 Panel Sterowania (10 przycisków)

```
➕ Dodaj Transakcję | 🔍 Szukaj po kategorii | 📊 Raport | 🔄 Odśwież | 
📋 Wszystkie | 📉 Wydatki | 📈 Przychody | ✏️ Edytuj | 🗑️ Usuń | 💾 Eksportuj
```

## 📊 Wymagania (Ocena 5.0)

✅ **Pobieranie danych od użytkownika** - Formularz dodawania i edycji transakcji  
✅ **Przetworzenie danych** - Filtrowanie, sortowanie, obliczenia, eksport  
✅ **Menu z opcjami** - Interfejs GUI z 10 przyciskami i dialogami  
✅ **Funkcje wbudowane i własne** - sum(), max(), min(), len(), list comprehension, lambda  
✅ **Listy i słowniki** - Kompleksowa struktura danych dla transakcji  
✅ **Kilka modułów** - main.py, operations.py, statistics.py, file_handler.py  
✅ **Zapis/odczyt pliku** - JSON + CSV + TXT (eksport wieloformatowy)
✅ **Edycja danych** - Pełna edycja istniejących transakcji
✅ **Zaawansowane filtrowanie** - Po typie, kategorii, indywidualnym ID
✅ **Raportowanie** - Szczegółowe raporty finansowe z eksportem  

## 🔧 Technologie

- **Python 3.x**
- **Tkinter** - Interfejs graficzny (GUI, dialog boxes)
- **JSON** - Przechowywanie danych
- **CSV** - Eksport do arkuszy kalkulacyjnych
- **Datetime** - Zarządzanie datami
- **Filedialog** - Okna zapisu/odczytu plików
- **OS** - Operacje na systemie plików

## Funkcje i Struktury Danych

### 19 Funkcji Własnych

**operations.py** (CRUD):
- `dodaj_transakcje()` - Dodanie nowej transakcji
- `wyswietl_wszystkie()` - Wyświetlenie wszystkich transakcji
- `usun_transakcje()` - Usunięcie transakcji
- `edytuj_transakcje()` - Edycja transakcji
- `pobierz_transakcje()` - Pobranie konkretnej transakcji
- `filtruj_po_typie()` - Filtrowanie po typie (wydatek/przychód)
- `filtruj_po_kategorii()` - Filtrowanie po kategorii

**statistics.py** (Analiza danych):
- `suma_wydatkow()` - Suma wszystkich wydatków
- `suma_przychodow()` - Suma wszystkich przychodów
- `oblicz_saldo()` - Bilans finansowy
- `srednia_wydatkow()` - Średnia wartość wydatku
- `max_wydatek()` - Największy wydatek
- `min_wydatek()` - Najmniejszy wydatek
- `wydatki_po_kategoriach()` - Analiza wydatków po kategoriach
- `liczba_transakcji()` - Liczba wszystkich transakcji
- `generuj_raport()` - Raport finansowy

**file_handler.py** (I/O):
- `wczytaj_transakcje()` - Odczyt z JSON
- `zapisz_transakcje()` - Zapis do JSON
- `utworz_transakcje()` - Tworzenie struktury transakcji
- `eksportuj_do_csv()` - Eksport do CSV
- `eksportuj_do_json()` - Eksport do JSON
- `eksportuj_transakcje()` - Eksport pojedynczej transakcji

### Struktury Danych

**Transakcja** (słownik):
```python
{
    "id": int,              # Unikalny identyfikator
    "typ": str,             # "wydatek" lub "przychód"
    "kategoria": str,       # np. "Jedzenie", "Transport"
    "kwota": float,         # Kwota w złotych
    "opis": str,            # Dodatkowe informacje
    "data": str             # Data w formacie "DD.MM.YYYY HH:MM:SS"
}
```

## 🎯 Przykładowe Kategorie

- Jedzenie
- Transport
- Rozrywka
- Edukacja
- Mieszkanie
- Zdrowie
- Inne

---

**Autor:** Marcel Górski