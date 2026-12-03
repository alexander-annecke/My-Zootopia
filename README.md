# My Zootopia

My Zootopia sucht Tierinformationen über die API Ninjas Animals API und erstellt daraus eine HTML-Seite mit Tierkarten. Wenn die Suche keine Treffer liefert, zeigt die Seite eine passende Meldung an.

## Voraussetzungen

- Python 3
- Ein API-Schlüssel für die API Ninjas Animals API

## Einrichtung

1. Repository klonen und in den Projektordner wechseln.
2. Abhängigkeiten installieren:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Im Projektstamm eine `.env`-Datei erstellen und den eigenen API-Schlüssel eintragen:

   ```dotenv
   API_KEY=dein_api_schluessel
   ```

   Die `.env`-Datei wird von Git ignoriert. Teile oder pushe sie nicht.

## Nutzung

Im Projektordner starten:

```bash
python animals_web_generator.py
```

Das Programm fragt nach einem Tiernamen und speichert die erzeugte Webseite als `animals.html`.
