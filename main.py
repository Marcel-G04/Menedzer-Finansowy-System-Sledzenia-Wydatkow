import tkinter as tk
from tkinter import messagebox, ttk, scrolledtext, simpledialog, filedialog
from operations import (
    dodaj_transakcje, wyswietl_wszystkie, usun_transakcje, 
    edytuj_transakcje, filtruj_po_typie, filtruj_po_kategorii, pobierz_transakcje
)
from statistics import generuj_raport
from file_handler import wczytaj_transakcje, eksportuj_do_csv, eksportuj_do_json, eksportuj_transakcje

# OKNO GŁÓWNE 
okno = tk.Tk()
okno.title("💰 Menedżer Finansowy - System Śledzenia Wydatków")
okno.geometry("1400x700")
okno.resizable(True, True)

# Kolory do designu
KOLOR_TLA = "#f0f0f0"
KOLOR_PRZYCISK = "#4CAF50"

okno.config(bg=KOLOR_TLA)

# FUNKCJE OBSŁUGI GUI

def dodaj_nowa_transakcje():
    """
    Otwiera nowe okno do dodawania transakcji.
    Pobiera dane z pól i waliduje je przed dodaniem.
    """
    # Tworzymy nowe okno (modalne)
    okno_dodaj = tk.Toplevel(okno)
    okno_dodaj.title("Dodaj Transakcję")
    okno_dodaj.geometry("400x350")
    okno_dodaj.transient(okno)  # Przywiąz do okna głównego
    
    # Frame dla wejścia danych
    frame_dane = ttk.Frame(okno_dodaj, padding="10")
    frame_dane.pack(fill=tk.BOTH, expand=True)
    
    # Typ transakcji
    ttk.Label(frame_dane, text="Typ:").grid(row=0, column=0, sticky="w", pady=5)
    typ_var = tk.StringVar(value="wydatek")
    ttk.Combobox(frame_dane, textvariable=typ_var, 
                 values=["wydatek", "przychód"], state="readonly").grid(row=0, column=1, sticky="ew")
    
    # Kategoria
    ttk.Label(frame_dane, text="Kategoria:").grid(row=1, column=0, sticky="w", pady=5)
    kategoria_entry = ttk.Entry(frame_dane)
    kategoria_entry.grid(row=1, column=1, sticky="ew", pady=5)
    
    # Kwota
    ttk.Label(frame_dane, text="Kwota (zł):").grid(row=2, column=0, sticky="w", pady=5)
    kwota_entry = ttk.Entry(frame_dane)
    kwota_entry.grid(row=2, column=1, sticky="ew", pady=5)
    
    # Opis
    ttk.Label(frame_dane, text="Opis:").grid(row=3, column=0, sticky="w", pady=5)
    opis_entry = ttk.Entry(frame_dane)
    opis_entry.grid(row=3, column=1, sticky="ew", pady=5)
    
    # Frame dla przycisków
    frame_btn = ttk.Frame(frame_dane)
    frame_btn.grid(row=4, column=0, columnspan=2, pady=20)
    
    def zapisz():
        """
        Waliduje dane i dodaje transakcję. Jeśli błąd, wyświetla komunikat.
        """
        try:
            typ = typ_var.get()
            kategoria = kategoria_entry.get().strip()
            kwota = float(kwota_entry.get())
            opis = opis_entry.get().strip()
            
            # Walidacja danych
            if not kategoria or not opis:
                messagebox.showwarning("Błąd", "Wszystkie pola są wymagane!")
                return
            
            if kwota <= 0:
                messagebox.showwarning("Błąd", "Kwota musi być większa od 0!")
                return
            
            # Dodajemy transakcję
            wynik = dodaj_transakcje(typ, kategoria, kwota, opis)
            messagebox.showinfo("Sukces", wynik)
            
            # Zamykamy okno i odświeżamy listę
            okno_dodaj.destroy()
            odswierz_liste()
            
        except ValueError:
            messagebox.showerror("Błąd", "Kwota musi być liczbą!")
    
    ttk.Button(frame_btn, text="Zapisz", command=zapisz).pack(side=tk.LEFT, padx=5)
    ttk.Button(frame_btn, text="Anuluj", command=okno_dodaj.destroy).pack(side=tk.LEFT, padx=5)
    
    frame_dane.columnconfigure(1, weight=1)

def usun_wybrana():
    """
    Otwiera okno dialogowe do wyboru transakcji do usunięcia.
    """
    transakcje = wczytaj_transakcje()
    
    if not transakcje:
        messagebox.showwarning("Uwaga", "Brak transakcji do usunięcia!")
        return
    
    # Tworzymy nowe okno (modalne)
    okno_usun = tk.Toplevel(okno)
    okno_usun.title("🗑️  Usuń Transakcję")
    okno_usun.geometry("500x400")
    okno_usun.transient(okno)  # Przywiąz do okna głównego
    
    # Etykieta
    ttk.Label(okno_usun, text="Wybierz transakcję do usunięcia:", 
              font=("Arial", 12)).pack(padx=10, pady=10)
    
    # Frame dla listy
    frame_lista = ttk.Frame(okno_usun)
    frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    # Listbox z transakcjami
    listbox = tk.Listbox(frame_lista, font=("Courier", 9), height=12)
    listbox.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
    
    # Scrollbar
    scrollbar = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=listbox.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    listbox.config(yscrollcommand=scrollbar.set)
    
    # Wstawiamy transakcje do listy
    for t in transakcje:
        item_text = f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']} | {t['data']}"
        listbox.insert(tk.END, item_text)
    
    # Frame dla przycisków
    frame_btn = ttk.Frame(okno_usun)
    frame_btn.pack(fill=tk.X, padx=10, pady=10)
    
    def usun_zaznaczona():
        """
        Usuwa wybraną transakcję po potwierdzeniu.
        """
        selekcja = listbox.curselection()
        if not selekcja:
            messagebox.showwarning("Uwaga", "Wybierz transakcję!")
            return
        
        # Pobieramy ID z wybranego wiersza
        zaznaczony_tekst = listbox.get(selekcja[0])
        id_transakcji = int(zaznaczony_tekst.split("]")[0].split("[")[1])
        
        # Pytamy o potwierdzenie
        if messagebox.askyesno("Potwierdzenie", f"Czy na pewno usunąć transakcję #{id_transakcji}?"):
            wynik = usun_transakcje(id_transakcji)
            messagebox.showinfo("Sukces", wynik)
            okno_usun.destroy()
            odswierz_liste()
    
    ttk.Button(frame_btn, text="✅ Usuń", command=usun_zaznaczona).pack(side=tk.LEFT, padx=5)
    ttk.Button(frame_btn, text="❌ Anuluj", command=okno_usun.destroy).pack(side=tk.LEFT, padx=5)

def odswierz_liste():
    """
    Odświeża listę transakcji w GUI.
    Czyta wszystkie transakcje i wyświetla je w polu tekstowym.
    """
    lista_transakcji.config(state=tk.NORMAL)
    lista_transakcji.delete(1.0, tk.END)
    
    tekst = wyswietl_wszystkie()
    lista_transakcji.insert(tk.END, tekst)
    
    lista_transakcji.config(state=tk.DISABLED)

def pokaz_raport():
    """
    Wyświetla szczegółowy raport finansowy w nowym oknie.
    """
    okno_raport = tk.Toplevel(okno)
    okno_raport.title("📊 Raport Finansowy")
    okno_raport.geometry("500x600")
    
    raport_tekst = scrolledtext.ScrolledText(okno_raport, wrap=tk.WORD, font=("Courier", 10))
    raport_tekst.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    raport = generuj_raport()
    raport_tekst.insert(tk.END, raport)
    raport_tekst.config(state=tk.DISABLED)

def filtruj_wydatki():
    """
    Filtruje i wyświetla tylko wydatki.
    """
    lista_transakcji.config(state=tk.NORMAL)
    lista_transakcji.delete(1.0, tk.END)
    
    wydatki = filtruj_po_typie("wydatek")
    
    if not wydatki:
        lista_transakcji.insert(tk.END, "Brak wydatków")
    else:
        tekst = ""
        for t in wydatki:
            tekst += f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']} | {t['data']}\n"
        lista_transakcji.insert(tk.END, tekst)
    
    lista_transakcji.config(state=tk.DISABLED)

def filtruj_przychody():
    """
    Filtruje i wyświetla tylko przychody.
    """
    lista_transakcji.config(state=tk.NORMAL)
    lista_transakcji.delete(1.0, tk.END)
    
    przychody = filtruj_po_typie("przychód")
    
    if not przychody:
        lista_transakcji.insert(tk.END, "Brak przychodów")
    else:
        tekst = ""
        for t in przychody:
            tekst += f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']} | {t['data']}\n"
        lista_transakcji.insert(tk.END, tekst)
    
    lista_transakcji.config(state=tk.DISABLED)

def edytuj_wybrana():
    """
    Otwiera okno dialogowe do wyboru i edycji transakcji.
    """
    transakcje = wczytaj_transakcje()
    
    if not transakcje:
        messagebox.showwarning("Uwaga", "Brak transakcji do edycji!")
        return
    
    # Tworzymy nowe okno (modalne)
    okno_edytuj = tk.Toplevel(okno)
    okno_edytuj.title("✏️  Edytuj Transakcję")
    okno_edytuj.geometry("500x400")
    okno_edytuj.transient(okno)
    
    # Etykieta
    ttk.Label(okno_edytuj, text="Wybierz transakcję do edycji:", 
              font=("Arial", 12)).pack(padx=10, pady=10)
    
    # Frame dla listy
    frame_lista = ttk.Frame(okno_edytuj)
    frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    # Listbox z transakcjami
    listbox = tk.Listbox(frame_lista, font=("Courier", 9), height=12)
    listbox.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
    
    # Scrollbar
    scrollbar = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=listbox.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    listbox.config(yscrollcommand=scrollbar.set)
    
    # Wstawiamy transakcje do listy
    for t in transakcje:
        item_text = f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']} | {t['data']}"
        listbox.insert(tk.END, item_text)
    
    # Frame dla przycisków
    frame_btn = ttk.Frame(okno_edytuj)
    frame_btn.pack(fill=tk.X, padx=10, pady=10)
    
    def edytuj_zaznaczona():
        """
        Otwiera okno do edycji wybranej transakcji.
        """
        selekcja = listbox.curselection()
        if not selekcja:
            messagebox.showwarning("Uwaga", "Wybierz transakcję!")
            return
        
        zaznaczony_tekst = listbox.get(selekcja[0])
        id_transakcji = int(zaznaczony_tekst.split("]")[0].split("[")[1])
        
        transakcja = pobierz_transakcje(id_transakcji)
        if not transakcja:
            messagebox.showerror("Błąd", "Nie znaleziono transakcji!")
            return
        
        okno_edytuj.destroy()
        
        # Otwieramy okno edycji
        okno_form = tk.Toplevel(okno)
        okno_form.title(f"Edytuj Transakcję #{id_transakcji}")
        okno_form.geometry("400x350")
        okno_form.transient(okno)
        
        frame_dane = ttk.Frame(okno_form, padding="10")
        frame_dane.pack(fill=tk.BOTH, expand=True)
        
        # Typ transakcji
        ttk.Label(frame_dane, text="Typ:").grid(row=0, column=0, sticky="w", pady=5)
        typ_var = tk.StringVar(value=transakcja["typ"])
        ttk.Combobox(frame_dane, textvariable=typ_var, 
                     values=["wydatek", "przychód"], state="readonly").grid(row=0, column=1, sticky="ew")
        
        # Kategoria
        ttk.Label(frame_dane, text="Kategoria:").grid(row=1, column=0, sticky="w", pady=5)
        kategoria_entry = ttk.Entry(frame_dane)
        kategoria_entry.insert(0, transakcja["kategoria"])
        kategoria_entry.grid(row=1, column=1, sticky="ew", pady=5)
        
        # Kwota
        ttk.Label(frame_dane, text="Kwota (zł):").grid(row=2, column=0, sticky="w", pady=5)
        kwota_entry = ttk.Entry(frame_dane)
        kwota_entry.insert(0, str(transakcja["kwota"]))
        kwota_entry.grid(row=2, column=1, sticky="ew", pady=5)
        
        # Opis
        ttk.Label(frame_dane, text="Opis:").grid(row=3, column=0, sticky="w", pady=5)
        opis_entry = ttk.Entry(frame_dane)
        opis_entry.insert(0, transakcja["opis"])
        opis_entry.grid(row=3, column=1, sticky="ew", pady=5)
        
        # Frame dla przycisków
        frame_btn = ttk.Frame(frame_dane)
        frame_btn.grid(row=4, column=0, columnspan=2, pady=20)
        
        def zapisz_edycje():
            """
            Zapisuje zmiany do transakcji.
            """
            try:
                typ = typ_var.get()
                kategoria = kategoria_entry.get().strip()
                kwota = float(kwota_entry.get())
                opis = opis_entry.get().strip()
                
                if not kategoria or not opis:
                    messagebox.showwarning("Błąd", "Wszystkie pola są wymagane!")
                    return
                
                if kwota <= 0:
                    messagebox.showwarning("Błąd", "Kwota musi być większa od 0!")
                    return
                
                wynik = edytuj_transakcje(id_transakcji, typ=typ, kategoria=kategoria, 
                                         kwota=kwota, opis=opis)
                messagebox.showinfo("Sukces", wynik)
                okno_form.destroy()
                odswierz_liste()
                
            except ValueError:
                messagebox.showerror("Błąd", "Kwota musi być liczbą!")
        
        ttk.Button(frame_btn, text="Zapisz", command=zapisz_edycje).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Anuluj", command=okno_form.destroy).pack(side=tk.LEFT, padx=5)
        
        frame_dane.columnconfigure(1, weight=1)
    
    ttk.Button(frame_btn, text="✏️  Edytuj", command=edytuj_zaznaczona).pack(side=tk.LEFT, padx=5)
    ttk.Button(frame_btn, text="❌ Anuluj", command=okno_edytuj.destroy).pack(side=tk.LEFT, padx=5)

def filtruj_po_kategorii_dialog():
    """
    Otwiera okno do wpisania kategorii i filtrowania transakcji.
    """
    # Pytamy użytkownika o kategorię
    kategoria = simpledialog.askstring("Filtruj po kategorii", 
                                       "Wpisz kategorię do wyszukania:",
                                       parent=okno)
    
    if not kategoria:
        return
    
    lista_transakcji.config(state=tk.NORMAL)
    lista_transakcji.delete(1.0, tk.END)
    
    transakcje = filtruj_po_kategorii(kategoria)
    
    if not transakcje:
        lista_transakcji.insert(tk.END, f"Brak transakcji w kategorii: {kategoria}")
    else:
        tekst = f"Transakcje w kategorii '{kategoria}':\n\n"
        for t in transakcje:
            tekst += f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']} | {t['data']}\n"
        lista_transakcji.insert(tk.END, tekst)
    
    lista_transakcji.config(state=tk.DISABLED)

def pobierz_transakcje_dialog():
    """
    Otwiera okno do wyboru opcji eksportu transakcji.
    """
    # Tworzymy nowe okno (modalne)
    okno_eksport = tk.Toplevel(okno)
    okno_eksport.title("💾 Pobierz/Eksportuj Transakcje")
    okno_eksport.geometry("500x300")
    okno_eksport.transient(okno)
    
    # Nagłówek
    ttk.Label(okno_eksport, text="Wybierz opcję eksportu:", 
              font=("Arial", 12, "bold")).pack(padx=10, pady=15)
    
    # Frame dla przycisków
    frame_btns = ttk.Frame(okno_eksport)
    frame_btns.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def eksportuj_wszystkie_csv():
        """Eksportuje wszystkie transakcje do CSV"""
        nazwa = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile="transakcje.csv"
        )
        if nazwa:
            sukces, wiadomosc = eksportuj_do_csv(nazwa)
            messagebox.showinfo("Eksport", wiadomosc)
            if sukces:
                okno_eksport.destroy()
    
    def eksportuj_wszystkie_json():
        """Eksportuje wszystkie transakcje do JSON"""
        nazwa = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile="transakcje_export.json"
        )
        if nazwa:
            sukces, wiadomosc = eksportuj_do_json(nazwa)
            messagebox.showinfo("Eksport", wiadomosc)
            if sukces:
                okno_eksport.destroy()
    
    def eksportuj_wybrana():
        """Otwiera okno do wyboru konkretnej transakcji do eksportu"""
        transakcje = wczytaj_transakcje()
        
        if not transakcje:
            messagebox.showwarning("Uwaga", "Brak transakcji do eksportu!")
            return
        
        okno_eksport.destroy()
        
        # Tworzymy okno wyboru
        okno_wybor = tk.Toplevel(okno)
        okno_wybor.title("📍 Wybierz Transakcję")
        okno_wybor.geometry("500x400")
        okno_wybor.transient(okno)
        
        ttk.Label(okno_wybor, text="Wybierz transakcję do eksportu:", 
                  font=("Arial", 12)).pack(padx=10, pady=10)
        
        frame_lista = ttk.Frame(okno_wybor)
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        listbox = tk.Listbox(frame_lista, font=("Courier", 9), height=12)
        listbox.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient=tk.VERTICAL, command=listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        listbox.config(yscrollcommand=scrollbar.set)
        
        for t in transakcje:
            item_text = f"[{t['id']}] {t['typ'].upper()} | {t['kategoria']} | {t['kwota']}zł | {t['opis']}"
            listbox.insert(tk.END, item_text)
        
        frame_btn = ttk.Frame(okno_wybor)
        frame_btn.pack(fill=tk.X, padx=10, pady=10)
        
        def eksportuj_zaznaczona():
            """Eksportuje wybraną transakcję"""
            selekcja = listbox.curselection()
            if not selekcja:
                messagebox.showwarning("Uwaga", "Wybierz transakcję!")
                return
            
            zaznaczony_tekst = listbox.get(selekcja[0])
            id_transakcji = int(zaznaczony_tekst.split("]")[0].split("[")[1])
            
            nazwa = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                initialfile=f"transakcja_{id_transakcji}.json"
            )
            if nazwa:
                sukces, wiadomosc = eksportuj_transakcje(id_transakcji, nazwa)
                messagebox.showinfo("Eksport", wiadomosc)
                if sukces:
                    okno_wybor.destroy()
        
        ttk.Button(frame_btn, text="💾 Eksportuj", command=eksportuj_zaznaczona).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="❌ Anuluj", command=okno_wybor.destroy).pack(side=tk.LEFT, padx=5)
    
    def eksportuj_raport():
        """Eksportuje raport do pliku"""
        raport = generuj_raport()
        
        nazwa = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile="raport_finansowy.txt"
        )
        if nazwa:
            try:
                with open(nazwa, 'w', encoding='utf-8') as f:
                    f.write(raport)
                messagebox.showinfo("Eksport", f"✅ Raport eksportowany do {nazwa}")
                okno_eksport.destroy()
            except IOError as e:
                messagebox.showerror("Błąd", f"❌ Błąd eksportu: {e}")
    
    # Przyciski opcji
    ttk.Button(frame_btns, text="📊 Wszystkie transakcje (CSV)", 
               command=eksportuj_wszystkie_csv).pack(fill=tk.X, pady=10)
    
    ttk.Button(frame_btns, text="📋 Wszystkie transakcje (JSON)", 
               command=eksportuj_wszystkie_json).pack(fill=tk.X, pady=10)
    
    ttk.Button(frame_btns, text="📍 Wybrana transakcja (JSON)", 
               command=eksportuj_wybrana).pack(fill=tk.X, pady=10)
    
    ttk.Button(frame_btns, text="📈 Raport finansowy (TXT)", 
               command=eksportuj_raport).pack(fill=tk.X, pady=10)

# BUDOWANIE INTERFEJSU

# Nagłówek
header_frame = tk.Frame(okno, bg=KOLOR_PRZYCISK)
header_frame.pack(fill=tk.X, pady=10)

title_label = tk.Label(header_frame, text="💰 Menedżer Wydatków 💰", 
                       font=("Arial", 18, "bold"), fg="white", bg=KOLOR_PRZYCISK)
title_label.pack(pady=10)

# Frame dla przycisków górnych
buttons_frame = ttk.Frame(okno)
buttons_frame.pack(fill=tk.X, padx=10, pady=5)

ttk.Button(buttons_frame, text="➕ Dodaj Transakcję", command=dodaj_nowa_transakcje).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="🔍 Szukaj po kategorii", command=filtruj_po_kategorii_dialog).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="📊 Raport", command=pokaz_raport).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="🔄 Odśwież", command=odswierz_liste).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="📋 Wszystkie", command=odswierz_liste).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="📉 Wydatki", command=filtruj_wydatki).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="📈 Przychody", command=filtruj_przychody).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="✏️  Edytuj", command=edytuj_wybrana).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="🗑️  Usuń", command=usun_wybrana).pack(side=tk.LEFT, padx=2)
ttk.Button(buttons_frame, text="� Eksportuj", command=pobierz_transakcje_dialog).pack(side=tk.LEFT, padx=2)

# Lista transakcji - ScrolledText aby dało się przewijać
lista_frame = ttk.LabelFrame(okno, text="📋 Wszystkie Transakcje", padding="5")
lista_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

lista_transakcji = tk.Text(lista_frame, wrap=tk.WORD, height=15, font=("Courier", 9), state=tk.DISABLED)
lista_transakcji.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

# Scrollbar dla listy
scrollbar = ttk.Scrollbar(lista_frame, orient=tk.VERTICAL, command=lista_transakcji.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
lista_transakcji.config(yscrollcommand=scrollbar.set)

# ZAŁADOWANIE DANYCH
odswierz_liste()

# URUCHOMIENIE APLIKACJI
if __name__ == "__main__":
    okno.mainloop()