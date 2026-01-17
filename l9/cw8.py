# Wyobraź sobie, że masz duży plik log.txt . Napisz program, który
# pyta użytkownika o szukane słowo (np. "ERROR") i zapisuje wszystkie linie zawierające to
# słowo do nowego pliku wyniki_wyszukiwania.txt .

with open("log.txt", "r", encoding="utf-8") as f, \
     open("wyniki_wyszukiwania.txt", "a", encoding="utf-8") as fi:
    
    for linia in f:
        if "error" in linia.lower():
            fi.write(linia)
