# -*- coding: utf-8 -*-
"""
Esporta words.db e le immagini in docs/, la versione statica pubblicata su GitHub Pages.
Uso: python build.py
"""
import json
import os
import shutil
import sqlite3

DB_NAME = "words.db"
OUT = "docs"


def main():
    os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cards = []
    for row in conn.execute("SELECT * FROM flashcards ORDER BY id"):
        card = dict(row)
        card.pop("to_review", None)  # la raccolta resta nel browser di chi studia
        image = (card.pop("image_url", None) or "").lstrip("/")
        card["image_url"] = ""
        if image.startswith("static/images/") and os.path.exists(image):
            name = os.path.basename(image)
            shutil.copyfile(image, os.path.join(OUT, "images", name))
            card["image_url"] = "images/" + name
        elif image.startswith("http"):
            card["image_url"] = image
        cards.append(card)
    conn.close()
    with open(os.path.join(OUT, "cards.json"), "w", encoding="utf-8") as f:
        json.dump(cards, f, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print(f"{len(cards)} carte esportate in {OUT}/cards.json")


if __name__ == "__main__":
    main()
