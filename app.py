from flask import Flask, render_template, jsonify, request, Response
import csv
import io
import sqlite3
import random

from seed_data import TOPIC_CARDS

app = Flask(__name__)
DB_NAME = "words.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS flashcards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            italian TEXT NOT NULL,
            article TEXT NOT NULL,
            german TEXT NOT NULL,
            plural TEXT,
            image_url TEXT
        )
    ''')

    cursor.execute("PRAGMA table_info(flashcards)")
    columns = [row[1] for row in cursor.fetchall()]
    if "image_url" not in columns:
        cursor.execute("ALTER TABLE flashcards ADD COLUMN image_url TEXT")
        conn.commit()
    if "to_review" not in columns:
        cursor.execute("ALTER TABLE flashcards ADD COLUMN to_review INTEGER NOT NULL DEFAULT 0")
        conn.commit()

    if "category" not in columns:
        cursor.execute("ALTER TABLE flashcards ADD COLUMN category TEXT NOT NULL DEFAULT 'nomi'")
        conn.commit()

    cursor.execute("SELECT COUNT(*) FROM flashcards")
    if cursor.fetchone()[0] == 0:
        initial_data = [
            ("il giorno", "der", "Tag", "die Tage"),
            ("il tempo / l'ora", "die", "Zeit", "die Zeiten"),
            ("l'anno", "das", "Jahr", "die Jahre"),
            ("la notte", "die", "Nacht", "die Nächte"),
            ("la settimana", "die", "Woche", "die Wochen"),
            ("il mese", "der", "Monat", "die Monate"),
            ("l'uomo / la persona", "der", "Mensch", "die Menschen"),
            ("la donna", "die", "Frau", "die Frauen"),
            ("il bambino", "das", "Kind", "die Kinder"),
            ("la casa", "das", "Haus", "die Häuser"),
            ("la città", "die", "Stadt", "die Städte"),
            ("la strada", "die", "Straße", "die Straßen"),
            ("il lavoro", "die", "Arbeit", "-"),
            ("il pane", "das", "Brot", "die Brote"),
            ("l'acqua", "das", "Wasser", "-"),
            ("il caffè", "der", "Kaffee", "die Kaffees"),
            ("il libro", "das", "Buch", "die Bücher"),
            ("la macchina / l'auto", "das", "Auto", "die Autos")
        ]
        cursor.executemany(
            "INSERT INTO flashcards (italian, article, german, plural) VALUES (?, ?, ?, ?)", 
            initial_data
        )
        conn.commit()

    # Verbi: (italiano, tedesco, 3a persona singolare)
    verbs = [
        ("lavorare", "arbeiten", "er arbeitet"),
        ("ricevere", "empfangen", "er empfängt"),
        ("mangiare", "essen", "er isst"),
        ("andare (con un mezzo) / guidare", "fahren", "er fährt"),
        ("trovare", "finden", "er findet"),
        ("dare", "geben", "er gibt"),
        ("andare", "gehen", "er geht"),
        ("tenere / fermarsi", "halten", "er hält"),
        ("chiamarsi", "heißen", "er heißt"),
        ("aiutare", "helfen", "er hilft"),
        ("venire", "kommen", "er kommt"),
        ("lasciare / lasciar fare", "lassen", "er lässt"),
        ("correre / camminare", "laufen", "er läuft"),
        ("imparare", "lernen", "er lernt"),
        ("leggere", "lesen", "er liest"),
        ("aprire", "öffnen", "er öffnet"),
        ("indovinare / consigliare", "raten", "er rät"),
        ("dormire", "schlafen", "er schläft"),
        ("essere", "sein", "er ist"),
        ("parlare", "sprechen", "er spricht"),
        ("studiare", "studieren", "er studiert"),
        ("ballare", "tanzen", "er tanzt"),
        ("incontrare", "treffen", "er trifft"),
        ("aspettare", "warten", "er wartet"),
        ("abitare", "wohnen", "er wohnt"),
    ]
    for italian, german, third in verbs:
        exists = cursor.execute(
            "SELECT 1 FROM flashcards WHERE category = 'verbi' AND german = ?", (german,)
        ).fetchone()
        if not exists:
            cursor.execute(
                "INSERT INTO flashcards (italian, article, german, plural, category) VALUES (?, '', ?, ?, 'verbi')",
                (italian, german, third)
            )
    conn.commit()

    if "topic" not in columns:
        cursor.execute("ALTER TABLE flashcards ADD COLUMN topic TEXT NOT NULL DEFAULT ''")
        conn.commit()

    # Carte dei temi: una carta e' identificata da (categoria, tedesco, articolo).
    # Se esiste gia' senza tema le assegno il tema, altrimenti la lascio dov'e'.
    for topic, entries in TOPIC_CARDS.items():
        for category, italian, article, german, note in entries:
            row = cursor.execute(
                "SELECT id, topic FROM flashcards WHERE category = ? AND german = ? AND article = ?",
                (category, german, article)
            ).fetchone()
            if row is None:
                cursor.execute(
                    "INSERT INTO flashcards (italian, article, german, plural, category, topic) VALUES (?, ?, ?, ?, ?, ?)",
                    (italian, article, german, note, category, topic)
                )
            elif not row[1]:
                cursor.execute("UPDATE flashcards SET topic = ? WHERE id = ?", (topic, row[0]))
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/cards', methods=['GET'])
def get_cards():
    only_collection = request.args.get('collection') == '1'
    category = request.args.get('category')
    topic = request.args.get('topic')
    query = 'SELECT * FROM flashcards WHERE 1 = 1'
    params = []
    if topic:
        query += ' AND topic = ?'
        params.append(topic)
    if only_collection:
        query += ' AND to_review = 1'
    if category and category != 'tutti':
        query += ' AND category = ?'
        params.append(category)
    conn = get_db_connection()
    cards = conn.execute(query, params).fetchall()
    conn.close()
    cards_list = [dict(card) for card in cards]
    random.shuffle(cards_list)
    return jsonify(cards_list)


@app.route('/export.csv')
def export_csv():
    # Separatore ';' e BOM UTF-8: Excel in italiano lo apre con colonne e accenti corretti
    conn = get_db_connection()
    rows = conn.execute(
        'SELECT italian, article, german, plural, category, topic, to_review FROM flashcards ORDER BY category, german'
    ).fetchall()
    conn.close()
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=';')
    writer.writerow(['Italiano', 'Articolo', 'Tedesco', 'Plurale / nota', 'Tipo', 'Tema', 'Da ripassare'])
    for r in rows:
        writer.writerow([r['italian'], r['article'], r['german'], r['plural'], r['category'], r['topic'], 'sì' if r['to_review'] else ''])
    return Response(
        '﻿' + buf.getvalue(),
        mimetype='text/csv; charset=utf-8',
        headers={'Content-Disposition': 'attachment; filename=parole.csv'},
    )


@app.route('/api/categories', methods=['GET'])
def get_categories():
    conn = get_db_connection()
    rows = conn.execute('SELECT category, COUNT(*) AS n FROM flashcards GROUP BY category').fetchall()
    conn.close()
    return jsonify({row['category']: row['n'] for row in rows})


@app.route('/api/topics', methods=['GET'])
def get_topics():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT topic, category, COUNT(*) AS n FROM flashcards WHERE topic != '' GROUP BY topic, category"
    ).fetchall()
    conn.close()
    result = {}
    for row in rows:
        result.setdefault(row['topic'], {})[row['category']] = row['n']
    return jsonify(result)


@app.route('/api/cards/<int:card_id>/collection', methods=['POST'])
def set_collection_flag(card_id):
    data = request.json or {}
    to_review = 1 if data.get('to_review') else 0

    conn = get_db_connection()
    conn.execute('UPDATE flashcards SET to_review = ? WHERE id = ?', (to_review, card_id))
    conn.commit()
    conn.close()

    return jsonify({"id": card_id, "to_review": bool(to_review)})

@app.route('/api/cards', methods=['POST'])
def add_card():
    data = request.json
    italian = data.get('italian')
    article = data.get('article')
    german = data.get('german')
    plural = data.get('plural', '')
    image_url = data.get('image_url', '')
    category = data.get('category', 'nomi')
    topic = data.get('topic', '')

    # L'articolo serve solo ai nomi
    if not italian or not german or (category == 'nomi' and not article):
        return jsonify({"error": "Campi obbligatori mancanti"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO flashcards (italian, article, german, plural, image_url, category, topic) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (italian, article or '', german, plural, image_url, category, topic)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({"id": new_id, "italian": italian, "article": article, "german": german, "plural": plural, "image_url": image_url, "category": category, "topic": topic}), 201

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)