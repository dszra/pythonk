# Użyj modułu pathlib , aby napisać skrypt, który tworzy
# strukturę folderów: Projekt/src , Projekt/data , Projekt/docs 

from pathlib import Path

projekt = Path("Projekt")

foldery = [
    projekt / "src",
    projekt / "data",
    projekt / "docs"
]

for sciezka in foldery:
    sciezka.mkdir(parents=True, exist_ok=True)
    print(f"Utworzono: {sciezka}")