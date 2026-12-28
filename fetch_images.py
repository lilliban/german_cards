# -*- coding: utf-8 -*-
"""
Scarica un'immagine rappresentativa per ogni parola tedesca nel database
usando l'API gratuita di Pixabay, e salva il percorso locale in image_url.

Uso:
    set PIXABAY_API_KEY=xxxxx   (PowerShell: $env:PIXABAY_API_KEY = "xxxxx")
    python fetch_images.py [--force]

--force  ri-scarica anche le parole che hanno gia' un'immagine.
"""
import os
import sys
import time
import sqlite3
import urllib.request
import urllib.parse
import json

DB_NAME = "words.db"
IMAGES_DIR = os.path.join("static", "images")
API_URL = "https://pixabay.com/api/"


def fetch_first_image_url(api_key, query):
    params = {
        "key": api_key,
        "q": query,
        "lang": "de",
        "image_type": "photo",
        "safesearch": "true",
        "per_page": 3,
    }
    url = API_URL + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=15) as resp:
        data = json.load(resp)
    hits = data.get("hits", [])
    if not hits:
        return None
    return hits[0]["webformatURL"]


def download(url, dest_path):
    req = urllib.request.Request(url, headers={"User-Agent": "german-cards-app"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        content = resp.read()
    with open(dest_path, "wb") as f:
        f.write(content)


def main():
    api_key = os.environ.get("PIXABAY_API_KEY")
    if not api_key:
        print("ERRORE: imposta la variabile d'ambiente PIXABAY_API_KEY con la tua chiave Pixabay.")
        sys.exit(1)

    force = "--force" in sys.argv

    os.makedirs(IMAGES_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # le frasi non hanno un'immagine sensata: le salto
    cursor.execute("SELECT id, german, image_url FROM flashcards WHERE category != 'frasi' ORDER BY id")
    rows = cursor.fetchall()

    updated, skipped, failed = 0, 0, 0

    for card_id, german, image_url in rows:
        if image_url and not force:
            skipped += 1
            continue

        try:
            img_url = fetch_first_image_url(api_key, german)
            if not img_url:
                print(f"[NESSUN RISULTATO] {german}")
                failed += 1
                time.sleep(0.3)
                continue

            dest_filename = f"{card_id}.jpg"
            dest_path = os.path.join(IMAGES_DIR, dest_filename)
            download(img_url, dest_path)

            local_url = f"/static/images/{dest_filename}"
            cursor.execute(
                "UPDATE flashcards SET image_url = ? WHERE id = ?",
                (local_url, card_id)
            )
            conn.commit()
            updated += 1
            print(f"[OK] {german} -> {local_url}")

        except Exception as e:
            print(f"[ERRORE] {german}: {e}")
            failed += 1

        time.sleep(0.3)  # rispetta i rate limit di Pixabay

    conn.close()
    print(f"\nCompletato. Aggiornate: {updated}, Saltate (gia' presenti): {skipped}, Fallite: {failed}")


if __name__ == "__main__":
    main()
