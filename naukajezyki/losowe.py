import json

def fwrite(name):
    words = {
        "Ciao": "Cześć",
        "nome": "imię",
        "Mi chiamo": "nazywam się"
    }

    with open("lekcja1.json", "w", encoding="utf-8") as f:
        json.dump(words, f, indent=4, ensure_ascii=False)

def fopen(name):
    with open(name, "r", encoding="utf-8") as f:
        data = json.load(f)


