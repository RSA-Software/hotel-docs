"""Confronta le schermate di Facile Hotel con guida.yml.

Uso, dalla radice del repository:

    python tools\\verifica-guida.py [cartella di FacileHotel]

Elenca i codici di guida.yml che non corrispondono più a una rotta (errore: esce con 1) e le schermate senza una pagina,
per le quali il programma apre l'indice del manuale. Pagine e ancore le controlla mkdocs, con tools/hooks/guida.py.
"""

import pathlib
import re
import sys

import yaml

# Prima dell'accesso, pagine di errore e rimandi: non hanno il pannello.
SENZA_GUIDA = {"home", "sign-in", "sign-up", "password-reset", "reimposta-password", "totp-enroll", "totp-verify", "404", "500"}

radice = pathlib.Path(__file__).resolve().parent.parent
app = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else r"C:\RSA.WEB\FacileHotel")
sorgente = (app / "src/router/index.ts").read_text(encoding="utf-8")
rotte = set(re.findall(r"^\s*name: '([^']+)'", sorgente, re.M))
rotte |= set(re.findall(r"rottaTabella\(\s*'[^']+',\s*'([^']+)'", sorgente))
codici = yaml.safe_load((radice / "guida.yml").read_text(encoding="utf-8"))

inesistenti = sorted(c for c in codici if c.split(".")[0] not in rotte)
scoperte = sorted(rotte - {c.split(".")[0] for c in codici} - SENZA_GUIDA)
print(f"{len(rotte)} schermate, {len(codici)} codici.")
for c in inesistenti:
    print(f"  codice senza schermata: {c}")
for c in scoperte:
    print(f"  schermata senza pagina: {c}")
sys.exit(1 if inesistenti else 0)
