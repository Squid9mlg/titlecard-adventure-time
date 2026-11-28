import os
import random
import requests

WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]
CARTELLA_FOTO = "foto"
ESTENSIONI = (".jpg", ".jpeg", ".png", ".webp", ".gif")

foto_disponibili = [
    f for f in os.listdir(CARTELLA_FOTO)
    if os.path.isfile(os.path.join(CARTELLA_FOTO, f))
    and f.lower().endswith(ESTENSIONI)
]

if not foto_disponibili:
    raise RuntimeError("Nessuna immagine trovata nella cartella 'foto'.")

foto_scelta = random.choice(foto_disponibili)
percorso_foto = os.path.join(CARTELLA_FOTO, foto_scelta)

with open(percorso_foto, "rb") as file_img:
    risposta = requests.post(
        WEBHOOK_URL,
        files={"file": (foto_scelta, file_img)},
        timeout=30,
    )

risposta.raise_for_status()
print("Title card inviata con successo.")
