import time

effekte = [
    ("Wunderkerzen & Brummer", "F1"),
    ("Blau-Silberne Rakete", "F2"),
    ("Silber-Kometen-Fächer", "F3"),
    ("Goldene Kugelbombe Finale", "F4")
]

print("=== PYROTECHNIK-ZÜNDANLAGE (PYTHON) ===")
for name, kategorie in effekte:
    print(f"[{kategorie}] Zünde: {name}...")
    time.sleep(1)
    print(">>> BOOM! Effekt aktiv! <<<\n")

print(f"Alle {len(effekte)} Effekte sicher gezündet!")
