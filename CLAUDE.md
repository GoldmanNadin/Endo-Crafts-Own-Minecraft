# Endo Craft

Minecraft-ähnliches Browserspiel. Der ganze Code steht in `index.html` (HTML, CSS, JavaScript, Three.js vom CDN).

**Vor Änderungen am Spiel `CODING-LEITFADEN.md` lesen.** Dort stehen Codeaufbau, Rezepte, Tests und der Ablauf.

## Immer gültig

- Alles bleibt in der einen Datei `index.html` und läuft per Doppelklick, ohne Server und ohne Build.
- Was schon geht, muss weiter gehen.
- Grosse Aufträge in Schritte teilen: ein Schritt, testen, Commit, dann der nächste.
- Fertiger Code, keine Platzhalter.
- Texte im Spiel und Code-Kommentare auf Englisch. Antworten im Chat auf Deutsch, einfach und ohne Fachwörter.
- Keine originalen Minecraft-Texturen, -Skins, -Töne oder -Logos. Texturen malt der Code selbst (16 × 16 Pixel).
- Der Spieler ist King Endo, ein friedlicher König: keine Waffen, Kämpfe oder Feinde.

## Leicht zu übersehen

- Neue Blöcke mit `defBlock` nur **ans Ende** der Blockliste. Spielstände speichern Blocknummern.
- Ein neuer Beruf muss in `JOBS` **und** in `JOBS_BY_KIND` stehen.
- Neue Tasten auch auf dem Startbildschirm (`#controls`) eintragen.
- Nach Umbauten an der Welt sagen, dass „Reset world“ nötig sein kann und den Spielstand löscht.

## Testen und berichten

- Den Schnelltest aus Teil 4 des Leitfadens ausführen und die neue Funktion im Browser ausprobieren.
- Zum Schluss kurz sagen: was neu ist, welche Tasten es gibt, was nicht geprüft wurde und auf welchem Branch es liegt.
