# -*- coding: utf-8 -*-
"""
Aggiunge a words.db le parole di Duolingo e degli appunti del corso.
Si puo' rilanciare: non crea doppioni. Poi: python build.py
"""
import sqlite3

DB_NAME = "words.db"


def rows(text):
    return [[p.strip() for p in line.split("|")] for line in text.strip().splitlines()]


# ---------------------------------------------------------------- DUOLINGO
# articolo | tedesco | italiano | plurale
DUO_NOMI = rows("""
die|Arbeit|il lavoro|-
der|Bahnhof|la stazione|die Bahnhöfe
die|Bibliothek|la biblioteca|die Bibliotheken
die|Brezel|il pretzel|die Brezeln
das|Brot|il pane|die Brote
der|Bruder|il fratello|die Brüder
der|Bäcker|il fornaio / panettiere|die Bäcker
die|Bäckerin|la fornaia / panettiera|die Bäckerinnen
die|Bäckerei|la panetteria|die Bäckereien
das|Café|il bar / la caffetteria|die Cafés
die|Cola|la cola|die Colas
das|Eis|il gelato / il ghiaccio|-
der|Euro|l'euro|die Euros
die|Frau|la donna / la signora / la moglie|die Frauen
der|Freund|l'amico / il ragazzo|die Freunde
der|Fußball|il calcio / il pallone|die Fußbälle
das|Glas|il bicchiere / il vetro|die Gläser
das|Handy|il cellulare|die Handys
das|Hotel|l'albergo|die Hotels
der|Imbiss|lo spuntino / il chiosco|die Imbisse
der|Kaffee|il caffè|die Kaffees
der|Keks|il biscotto|die Kekse
der|Kellner|il cameriere|die Kellner
der|Kuchen|la torta|die Kuchen
die|Kunst|l'arte|die Künste
der|Käse|il formaggio|die Käse
der|Lehrer|l'insegnante (uomo)|die Lehrer
die|Lehrerin|l'insegnante (donna)|die Lehrerinnen
die|Mama|la mamma|die Mamas
der|Mann|l'uomo / il marito|die Männer
die|Mathe|la matematica|-
die|Milch|il latte|-
die|Musik|la musica|-
der|Musiker|il musicista|die Musiker
die|Musikerin|la musicista|die Musikerinnen
das|Obst|la frutta|-
der|Papa|il papà|die Papas
der|Park|il parco|die Parks
die|Party|la festa|die Partys
die|Pizza|la pizza|die Pizzen
die|Rechnung|il conto|die Rechnungen
das|Restaurant|il ristorante|die Restaurants
der|Salat|l'insalata|die Salate
das|Sandwich|il panino|die Sandwiches
das|Schnitzel|la cotoletta|die Schnitzel
die|Schwester|la sorella|die Schwestern
der|Sohn|il figlio|die Söhne
der|Sport|lo sport|-
die|Stadt|la città|die Städte
die|Suppe|la zuppa|die Suppen
das|Taxi|il taxi|die Taxis
der|Tee|il tè|die Tees
das|Tennis|il tennis|-
der|Tisch|il tavolo|die Tische
die|Tochter|la figlia|die Töchter
die|Toilette|il bagno|die Toiletten
die|U-Bahn|la metropolitana|die U-Bahnen
die|Universität|l'università|die Universitäten
der|Verkäufer|il commesso|die Verkäufer
die|Verkäuferin|la commessa|die Verkäuferinnen
das|Wasser|l'acqua|-
die|Wurst|la salsiccia / il salume|die Würste
das|Yoga|lo yoga|-
der|Zucker|lo zucchero|-
die|Katze|il gatto|die Katzen
das|Pferd|il cavallo|die Pferde
die|Freundin|l'amica / la ragazza|die Freundinnen
die|Eltern|i genitori|solo plurale
die|Karte|la carta / il biglietto|die Karten
""")

# tedesco | italiano | 3a persona
DUO_VERBI = rows("""
besuchen|visitare / andare a trovare|er besucht
brauchen|avere bisogno di|er braucht
gehen|andare|er geht
joggen|fare jogging|er joggt
kosten|costare / assaggiare|er kostet
machen|fare|er macht
riechen|avere odore / annusare|er riecht
schmecken|avere sapore / piacere (di cibo)|er schmeckt
schwimmen|nuotare|er schwimmt
spielen|giocare / suonare|er spielt
studieren|studiare (all'università)|er studiert
trinken|bere|er trinkt
wandern|fare escursioni|er wandert
wohnen|abitare|er wohnt
zahlen|pagare|er zahlt
""")

# italiano dei soli aggettivi: tedesco | italiano
DUO_AGGETTIVI = rows("""
alt|vecchio / anziano
billig|economico
cool|figo
durstig|assetato
frisch|fresco
geöffnet|aperto
groß|grande / alto
gut|buono / bene
höflich|cortese / educato
hungrig|affamato
interessant|interessante
klein|piccolo / basso
komisch|strano
laut|rumoroso / forte
lecker|delizioso
lustig|divertente
müde|stanco
nett|gentile
pünktlich|puntuale
satt|sazio
sauber|pulito
schlecht|cattivo
schön|bello
sportlich|sportivo
stressig|stressante
süß|dolce / carino
warm|caldo
""")

DUO_ALTRO = rows("""
aber|ma / però
bar|in contanti
Berlin|Berlino
bitte|per favore / prego
da drüben|laggiù
danke|grazie
das|questo / ciò (anche articolo neutro)
dein|tuo
der|il (articolo maschile)
die|la / i / le (articolo femminile e plurale)
draußen|fuori
drei|tre
du|tu
ein|un / uno
eine|una
er|egli / lui
ganz|tutto / del tutto
hier|qui
ich|io
in|in / a
ins|nel / al (in + das)
ja|sì
jetzt|adesso
links|a sinistra
London|Londra
mehr|più / di più
mein|mio
mit|con
nach Hause|a casa (moto a luogo)
nein|no
nicht|non
nie|mai
oder|o / vero?
oft|spesso
okay|va bene
Paris|Parigi
rechts|a destra
schade|peccato
sehr|molto
sie|lei / essi
Tokio|Tokyo
Toronto|Toronto
und|e
vier|quattro
was|che cosa
wie|come
wir|noi
wirklich|davvero
wo|dove
zu|troppo / a / verso
zwei|due
""")

# tedesco | italiano
DUO_FRASI = rows("""
Entschuldigung|scusi
freut mich|piacere
guck mal|guarda un po'
hallo|ciao
hey|ehi
mach's gut|stammi bene
mit Karte|con carta
oh|oh
sorry|scusa
spät dran|in ritardo
tschüss|ciao (congedo)
das ist|questo è
ich bin|io sono
ich komme aus|vengo da
und du?|e tu?
was ist los?|che succede?
wie geht's?|come va?
wo ist …?|dov'è …?
Hallo, Kaffee.|Ciao, caffè.
Tee mit Milch, bitte.|Tè con latte, per favore.
Kekse und Kaffee, bitte!|Biscotti e caffè, per favore!
Kaffee mit Zucker, bitte!|Caffè con zucchero, per favore!
Danke, tschüss!|Grazie, ciao!
Hallo, ich bin Anna!|Ciao, sono Anna!
Ich komme aus Berlin.|Vengo da Berlino.
Freut mich, David!|Piacere, David!
Ich bin David, und du?|Io sono David, e tu?
Hallo, ich komme aus Tokio!|Ciao, vengo da Tokyo!
Das ist mein Sohn.|Questo è mio figlio.
Hallo, das ist mein Bruder, David.|Ciao, questo è mio fratello, David.
Das ist meine Tochter, Lisa.|Questa è mia figlia, Lisa.
Meine Schwester ist nett.|Mia sorella è gentile.
Ich bin Mia.|Io sono Mia.
Lisa ist hungrig!|Lisa ha fame!
Das Restaurant ist gut und billig.|Il ristorante è buono ed economico.
Das Brot ist lecker und frisch!|Il pane è delizioso e fresco!
Der Salat ist billig!|L'insalata è economica!
Die Pizza ist lecker.|La pizza è deliziosa.
Hallo, wo ist die Bäckerei?|Ciao, dov'è la panetteria?
Die U-Bahn ist da drüben!|La metropolitana è là!
Der Park ist groß!|Il parco è grande!
Wo ist das Restaurant?|Dove si trova il ristorante?
Die Stadt ist groß und schön!|La città è grande e bella!
Alex, bist du Musiker?|Alex, sei un musicista?
Ja, mein Papa ist Bäcker.|Sì, mio papà è un panettiere.
Ist deine Schwester Musikerin?|Tua sorella è musicista?
Nein, meine Mama ist Musikerin.|No, mia mamma è musicista.
Mein Bruder ist Lehrer.|Mio fratello è insegnante.
Bist du sportlich?|Sei sportivo?
Ja, mein Bruder schwimmt!|Sì, mio fratello nuota!
Spielst du Tennis?|Giochi a tennis?
Ich mache Yoga.|Faccio yoga.
Meine Frau ist sportlich.|Mia moglie è sportiva.
Brauchen wir mehr Tee?|Abbiamo bisogno di più tè?
Ja, ich brauche Pizza!|Sì, ho bisogno di pizza!
Die Party ist zu laut, Alex.|La festa è troppo rumorosa, Alex.
Wo ist die Toilette?|Dov'è il bagno?
Wir sind sehr durstig.|Noi siamo molto assetati.
Oh, ein Wasser kostet vier Euro!|Oh, un'acqua costa quattro euro!
Ein Sandwich mit Käse kostet vier Euro.|Un panino con formaggio costa quattro euro.
Entschuldigung, kostet ein Eis drei Euro?|Scusi, un gelato costa tre euro?
Der Imbiss ist wirklich gut.|Lo spuntino è davvero buono.
Eine Cola kostet zwei Euro.|Una cola costa due euro.
Das Obst riecht nicht frisch.|La frutta non ha un odore fresco.
Der Kuchen schmeckt zu süß.|La torta ha un sapore troppo dolce.
Ist das Eis süß?|Il gelato è dolce?
Der Tisch ist zu klein.|Il tavolo è troppo piccolo.
Ich zahle mit Karte.|Pago con carta.
Was machst du hier?|Cosa fai qui?
Wo wohnst du, Alex?|Dove abiti, Alex?
Wie ist deine Arbeit?|Com'è il tuo lavoro?
Studierst du Mathe?|Studi matematica?
Wie geht's, Anna?|Come va, Anna?
Hast du einen Bruder?|Hai un fratello?
Meine Eltern sind sehr kreativ.|I miei genitori sono molto creativi.
Ja, ich habe eine Schwester.|Sì, io ho una sorella.
Wir haben ein Pferd und eine Katze.|Abbiamo un cavallo e un gatto.
Kommt deine Freundin aus Tokio?|La tua amica viene da Tokyo?
""")

# ------------------------------------------------------------------- CORSO
# tedesco | italiano | 3a persona | Partizip II   (vuoto = non indicato)
CORSO_VERBI = rows("""
lernen|imparare / studiare|er lernt|hat gelernt
telefonieren|telefonare|er telefoniert|hat telefoniert
trinken|bere|er trinkt|hat getrunken
studieren|studiare (all'università)|er studiert|hat studiert
kochen|cucinare|er kocht|hat gekocht
lachen|ridere|er lacht|hat gelacht
bauen|costruire|er baut|hat gebaut
schreiben|scrivere|er schreibt|hat geschrieben
gehen|andare|er geht|ist gegangen
reparieren|riparare|er repariert|hat repariert
kaufen|comprare|er kauft|hat gekauft
spielen|giocare / suonare|er spielt|hat gespielt
hören|ascoltare / sentire|er hört|hat gehört
wohnen|abitare (+ in)|er wohnt|hat gewohnt
kommen|venire / essere originario (+ aus)|er kommt|ist gekommen
arbeiten|lavorare|er arbeitet|hat gearbeitet
tragen|portare / indossare|er trägt|hat getragen
fahren|guidare / andare con un mezzo|er fährt|ist gefahren
sprechen|parlare|er spricht|hat gesprochen
essen|mangiare|er isst|hat gegessen
suchen|cercare|er sucht|hat gesucht
lesen|leggere|er liest|hat gelesen
sehen|vedere|er sieht|hat gesehen
sein|essere|er ist|ist gewesen
haben|avere|er hat|hat gehabt
nehmen|prendere|er nimmt|hat genommen
brauchen|avere bisogno / servire|er braucht|hat gebraucht
leben|vivere|er lebt|hat gelebt
heißen|chiamarsi|er heißt|hat geheißen
einladen|invitare (separabile)|er lädt ein|hat eingeladen
kennen|conoscere|er kennt|hat gekannt
kommunizieren|comunicare|er kommuniziert|hat kommuniziert
aufstehen|alzarsi (separabile)|er steht auf|ist aufgestanden
frühstücken|fare colazione|er frühstückt|hat gefrühstückt
trainieren|allenarsi|er trainiert|hat trainiert
dürfen|potere (avere il permesso)|er darf|hat gedurft
können|potere / saper fare|er kann|hat gekonnt
mögen|piacere / gradire|er mag|hat gemocht
möchten|vorrei (desiderare)|er möchte|
müssen|dovere (necessità)|er muss|hat gemusst
sollen|dovere (consiglio / dovere morale)|er soll|hat gesollt
wollen|volere|er will|hat gewollt
machen|fare|er macht|hat gemacht
putzen|pulire|er putzt|hat geputzt
warten|aspettare|er wartet|hat gewartet
aufräumen|riordinare (separabile)|er räumt auf|hat aufgeräumt
einkaufen|fare la spesa (separabile)|er kauft ein|hat eingekauft
erzählen|raccontare|er erzählt|hat erzählt
schlafen|dormire|er schläft|hat geschlafen
abwaschen|lavare i piatti (separabile)|er wäscht ab|hat abgewaschen
helfen|aiutare|er hilft|hat geholfen
finden|trovare|er findet|hat gefunden
laufen|correre / camminare|er läuft|ist gelaufen
bleiben|restare|er bleibt|ist geblieben
sitzen|essere seduto|er sitzt|ist gesessen
einsteigen|salire (su un mezzo)|er steigt ein|ist eingestiegen
antragen|offrire / proporre|er trägt an|hat angetragen
auftragen|applicare / spalmare|er trägt auf|hat aufgetragen
austragen|consegnare / recapitare|er trägt aus|hat ausgetragen
beitragen|contribuire|er trägt bei|hat beigetragen
eintragen|registrare / iscrivere|er trägt ein|hat eingetragen
ertragen|sopportare|er erträgt|hat ertragen
nachtragen|aggiungere in seguito|er trägt nach|hat nachgetragen
übertragen|trasferire / trasmettere|er überträgt|hat übertragen
vortragen|esporre / recitare|er trägt vor|hat vorgetragen
wegtragen|portare via|er trägt weg|hat weggetragen
zusammentragen|raccogliere / compilare|er trägt zusammen|hat zusammengetragen
abtragen|consumare / rimuovere|er trägt ab|hat abgetragen
backen|cuocere al forno|er bäckt|hat gebacken
beißen|mordere|er beißt|hat gebissen
betrügen|imbrogliare / tradire|er betrügt|hat betrogen
biegen|piegare|er biegt|hat gebogen
bieten|offrire|er bietet|hat geboten
binden|legare|er bindet|hat gebunden
bitten|pregare / chiedere|er bittet|hat gebeten
blasen|soffiare|er bläst|hat geblasen
braten|arrostire / friggere|er brät|hat gebraten
brechen|rompere|er bricht|hat gebrochen
brennen|bruciare|er brennt|hat gebrannt
bringen|portare|er bringt|hat gebracht
empfangen|ricevere|er empfängt|hat empfangen
empfehlen|consigliare|er empfiehlt|hat empfohlen
empfinden|provare / percepire|er empfindet|hat empfunden
erlöschen|spegnersi|er erlischt|ist erloschen
erschrecken|spaventarsi|er erschrickt|hat erschrocken
fallen|cadere|er fällt|ist gefallen
fangen|catturare / afferrare|er fängt|hat gefangen
fliegen|volare|er fliegt|ist geflogen
frieren|avere freddo / gelare|er friert|hat gefroren
geben|dare|er gibt|hat gegeben
gelingen|riuscire|er gelingt|ist gelungen
gelten|valere|er gilt|hat gegolten
geraten|finire (in una situazione)|er gerät|ist geraten
geschehen|accadere|es geschieht|ist geschehen
gewinnen|vincere|er gewinnt|hat gewonnen
gießen|versare / annaffiare|er gießt|hat gegossen
gleichen|assomigliare|er gleicht|hat geglichen
gleiten|scivolare|er gleitet|ist geglitten
graben|scavare|er gräbt|hat gegraben
greifen|afferrare|er greift|hat gegriffen
halten|tenere / fermarsi|er hält|hat gehalten
hängen|essere appeso / appendere|er hängt|hat gehangen / gehängt
heben|sollevare|er hebt|hat gehoben
klingen|suonare (sembrare)|er klingt|hat geklungen
laden|caricare|er lädt|hat geladen
lassen|lasciare|er lässt|hat gelassen
leihen|prestare|er leiht|hat geliehen
liegen|essere disteso / trovarsi|er liegt|hat gelegen
lügen|mentire|er lügt|hat gelogen
meiden|evitare|er meidet|hat gemieden
messen|misurare|er misst|hat gemessen
misslingen|fallire|er misslingt|ist misslungen
nennen|nominare / chiamare|er nennt|hat genannt
pfeifen|fischiare|er pfeift|hat gepfiffen
raten|consigliare / indovinare|er rät|hat geraten
reiben|strofinare / grattugiare|er reibt|hat gerieben
reißen|strappare|er reißt|hat gerissen
reiten|cavalcare|er reitet|ist geritten
rennen|correre|er rennt|ist gerannt
riechen|avere odore / annusare|er riecht|hat gerochen
ringen|lottare|er ringt|hat gerungen
rufen|chiamare / gridare|er ruft|hat gerufen
scheiden|separare|er scheidet|hat geschieden
scheinen|splendere / sembrare|er scheint|hat geschienen
schieben|spingere|er schiebt|hat geschoben
schießen|sparare / tirare|er schießt|hat geschossen
schlagen|battere / colpire|er schlägt|hat geschlagen
schleichen|muoversi di soppiatto|er schleicht|ist geschlichen
schließen|chiudere|er schließt|hat geschlossen
schmelzen|sciogliersi|er schmilzt|ist geschmolzen
schneiden|tagliare|er schneidet|hat geschnitten
schreien|urlare|er schreit|hat geschrien
schreiten|avanzare a passi|er schreitet|ist geschritten
schweigen|tacere|er schweigt|hat geschwiegen
schwimmen|nuotare|er schwimmt|ist geschwommen
schwinden|diminuire / svanire|er schwindet|ist geschwunden
schwingen|oscillare|er schwingt|hat geschwungen
schwören|giurare|er schwört|hat geschworen
senden|inviare|er sendet|hat gesandt
singen|cantare|er singt|hat gesungen
sinken|calare / affondare|er sinkt|ist gesunken
springen|saltare|er springt|ist gesprungen
stechen|pungere|er sticht|hat gestochen
stehen|stare in piedi|er steht|hat gestanden
stehlen|rubare|er stiehlt|hat gestohlen
steigen|salire|er steigt|ist gestiegen
stinken|puzzare|er stinkt|hat gestunken
streichen|dipingere / cancellare|er streicht|hat gestrichen
streiten|litigare|er streitet|hat gestritten
treffen|incontrare|er trifft|hat getroffen
treten|calpestare / entrare|er tritt|hat getreten
tun|fare|er tut|hat getan
vergessen|dimenticare|er vergisst|hat vergessen
verlieren|perdere|er verliert|hat verloren
wachsen|crescere|er wächst|ist gewachsen
waschen|lavare|er wäscht|hat gewaschen
werben|fare pubblicità / corteggiare|er wirbt|hat geworben
werden|diventare|er wird|ist geworden
werfen|lanciare|er wirft|hat geworfen
wiegen|pesare|er wiegt|hat gewogen
wissen|sapere|er weiß|hat gewusst
ziehen|tirare|er zieht|hat gezogen
zwingen|costringere|er zwingt|hat gezwungen
""")

CORSO_FRASI = rows("""
Ich wohne in Berlin.|Abito a Berlino.
Er wohnt in einer Wohnung im Zentrum.|Abita in un appartamento in centro.
Wir leben in Deutschland.|Viviamo in Germania.
Sie lebt sehr glücklich.|Lei vive molto felicemente.
""")


def upsert(cur, source, category, german, italian, article="", note="", perfekt=""):
    """Se la parola c'e' gia' aggiunge solo la provenienza (e il Perfekt), altrimenti la inserisce."""
    found = cur.execute(
        "SELECT id, source, perfekt FROM flashcards "
        "WHERE category = ? AND lower(german) = lower(?) AND article = ?",
        (category, german, article),
    ).fetchall()
    if not found:
        cur.execute(
            "INSERT INTO flashcards (italian, article, german, plural, category, source, perfekt) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (italian, article, german, note, category, source, perfekt),
        )
        return 1
    for card_id, old_source, old_perfekt in found:
        sources = set(filter(None, old_source.split(","))) | {source}
        cur.execute(
            "UPDATE flashcards SET source = ?, perfekt = ? WHERE id = ?",
            (",".join(sorted(sources)), old_perfekt or perfekt, card_id),
        )
    return 0


def main():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    columns = [r[1] for r in cur.execute("PRAGMA table_info(flashcards)")]
    for column in ("source", "perfekt"):
        if column not in columns:
            cur.execute(f"ALTER TABLE flashcards ADD COLUMN {column} TEXT NOT NULL DEFAULT ''")

    added = 0
    for art, de, it, pl in DUO_NOMI:
        added += upsert(cur, "duolingo", "nomi", de, it, art, pl)
    for de, it, er in DUO_VERBI:
        added += upsert(cur, "duolingo", "verbi", de, it, note=er)
    for category, data in (("aggettivi", DUO_AGGETTIVI), ("altro", DUO_ALTRO), ("frasi", DUO_FRASI)):
        for de, it in data:
            added += upsert(cur, "duolingo", category, de, it)
    for de, it, er, perfekt in CORSO_VERBI:
        added += upsert(cur, "corso", "verbi", de, it, note=er, perfekt=perfekt)
    for de, it in CORSO_FRASI:
        added += upsert(cur, "corso", "frasi", de, it)

    conn.commit()
    total = cur.execute("SELECT COUNT(*) FROM flashcards").fetchone()[0]
    by_source = {
        s: cur.execute("SELECT COUNT(*) FROM flashcards WHERE source LIKE ?", (f"%{s}%",)).fetchone()[0]
        for s in ("duolingo", "corso")
    }
    conn.close()
    print(f"Nuove carte: {added}. Totale: {total}. Per provenienza: {by_source}")


if __name__ == "__main__":
    main()
