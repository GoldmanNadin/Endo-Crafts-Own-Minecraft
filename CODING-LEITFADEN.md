# Coding-Leitfaden

Dieser Leitfaden fasst zusammen, was sich in den bisherigen Claude-Code-Chats bewährt hat.
Er gilt für Endo Craft. Die Teile 1 bis 4 passen auch für die anderen Projekte (Spiele, Lern-Apps, Werkzeuge).

**So liest du die Markierungen**

| Zeichen | Bedeutung |
|---|---|
| 📌 | Vorgabe: hast du in einem Chat selbst so verlangt |
| 💡 | Erfahrung: hat sich beim Bauen gezeigt, meist nach einem Fehler |
| 🔧 | Empfehlung: Vorschlag, noch nicht von dir bestätigt |

---

## 1. Das Wichtigste in Kürze

1. 📌 **Eine einzige HTML-Datei.** Doppelklick, läuft. Kein Server, keine Installation.
2. 📌 **Was schon geht, bleibt heil.** Neue Funktionen dürfen nichts Bestehendes kaputt machen.
3. 📌 **Schritt für Schritt.** Ein Schritt, testen, speichern (Commit), dann erst der nächste.
4. 📌 **Fertiger Code.** Keine Platzhalter, keine halben Funktionen.
5. 📌 **Nur eigene Grafiken, Töne und Logos.** Nichts aus dem originalen Minecraft.
6. 📌 **Einfach erklären.** Am Schluss kurz sagen, was neu ist und welche Tasten es gibt.
7. 💡 **Ehrlich berichten.** Klar trennen: getestet, nicht getestet, noch offen.

---

## 2. Regeln für den Code

### Aufbau

- 📌 HTML, CSS und JavaScript stehen zusammen in einer Datei.
- 📌 Der Code ist sauber und in kommentierte Abschnitte gegliedert.
- 💡 Jeder Abschnitt bekommt eine Nummer und eine Überschrift im gleichen Stil:

  ```js
  /* =====================================================================
     17. FACTS BLOCK – random, useless, ironic facts based on real game data
     To add your own fact: add one more line to the FACTS list below.
     ===================================================================== */
  ```

- 💡 Feste Werte (Grössen, Sichtweite, Tageslänge) stehen oben bei `CONFIGURATION`, nicht verstreut im Code.
- 💡 Inhalte sind Listen, keine Sonderfälle. Ein neuer Fakt, Block oder Beruf soll im Idealfall **eine neue Zeile** sein.
- 💡 Was du selbst ändern willst, muss ohne Programmierwissen lesbar sein. Beispiel: Beim Skin von King Endo ist jeder Buchstabe ein Pixel.

### Speichern

- 📌 Der Spielstand liegt im `localStorage` und übersteht das Schliessen des Browsers.
- 💡 Der Schlüssel trägt eine Versionsnummer, zum Beispiel `endocraft_save_v1`.
- 💡 Laden und Speichern stehen in `try/catch`. Ein kaputter Spielstand darf das Spiel nicht blockieren.
- 💡 Der Spielstand hängt am **Browser**, nicht an der Datei. In einem anderen Browser beginnt man von vorne.
- 💡 Bei Werkzeugen mit wichtigen Daten (Noten, Notizen) gehört ein Export und Import als JSON dazu.
- 💡 Löschen nur mit Rückfrage.

### Geschwindigkeit

- 📌 Das Spiel muss flüssig laufen.
- 💡 Nur Figuren, Fahnen und Fahrzeuge in der Nähe werden bewegt.
- 💡 Viele gleiche Teile werden zu einem Objekt zusammengefasst, zum Beispiel ein Mesh pro Chunk.
- 💡 Bewegungen rechnen mit der vergangenen Zeit (`dt`), nicht mit der Anzahl Bilder.

### Sprache

- 📌 Endo Craft: Alle Texte **im Spiel** sind Englisch.
- 💡 Schul- und Lernprojekte sind Deutsch.
- 💡 Kommentare bleiben in der Sprache, die die Datei schon hat. In Endo Craft ist das Englisch.

### Bedienung und Aussehen

- 📌 Der Bildschirm bleibt aufgeräumt: aufklappbare Tabs statt langer Listen, kurze Hinweise statt Legenden-Block.
- 📌 Bewährte Tasten sind voreingestellt. Bei Murmels Gipfelsturm lassen sie sich zusätzlich ändern.
- 📌 Lern-Apps brauchen bei Bedarf eine iPad-Fassung als **eigene Kopie**. Das Original bleibt, wie es ist.
- 💡 Am Tablet zählen grosse Knöpfe und Antippen statt Ziehen.
- 📌 Nach dem gewünschten Aussehen richten. Beim Flugsimulator war das ein echtes Foto-Cockpit statt 3D und ohne Person.
  🔧 Deshalb früh ein Bild zeigen, bevor lange weitergebaut wird.

### Wann eine Datei nicht mehr reicht

💡 Endo Craft und die meisten Projekte bleiben bei einer Datei. Flugsimulator und Ego-Shooter waren dafür zu gross.
Dort liegt der Code in `src/`, und das Werkzeug Vite baut daraus am Ende **trotzdem eine einzige HTML-Datei**.

💡 Beim Notenrechner wurde zusätzlich ein Windows-Programm gebaut und danach wieder entfernt, weil HTML gereicht hat.
Lehre: Zusätze erst bauen, wenn sie gewünscht sind.

---

## 3. So läuft eine Änderung ab

1. **Lesen.** Zuerst den betroffenen Abschnitt ansehen, nicht losschreiben.
2. **Klären.** 📌 Bei echten Unklarheiten fragen. Kleine Entscheidungen selbst treffen und am Schluss nennen.
3. **Aufteilen.** Grosse Wünsche in nummerierte Schritte zerlegen.
4. **Bauen.** Nur den aktuellen Schritt.
5. **Testen.** Siehe Teil 4.
6. **Speichern.** Ein Commit pro Schritt, mit einer Nachricht, die sagt, was jetzt geht.
7. **Berichten.** Was ist neu, welche Tasten, was wurde nicht geprüft.

### Fehler beheben

💡 Beispiel Zermatt (Murmels Gipfelsturm): Man fiel unter einen Holzsteg und kam nicht mehr hoch.

1. Den Fehler nachstellen.
2. Die **Ursache** finden. Der Steg war von unten fest wie eine Decke.
3. Die Ursache beheben. Eine Anleitung, wie man den Fehler umgeht, wäre keine Lösung gewesen.
4. Gegenprobe: Der Test muss in der alten Version scheitern und in der neuen klappen.

### Git und GitHub

- 💡 Gearbeitet wird auf einem eigenen Branch, nicht direkt auf dem Hauptstand.
- 💡 **„Hochgeladen“ heisst nicht „im Hauptstand“.** Immer dazusagen, auf welchem Branch die neue Version liegt.
- 💡 Der Hauptstand heisst nicht überall `main`. Vorher nachsehen.
- 📌 Eine zweite Version kommt als **neue Datei** dazu (zum Beispiel `prototype.html`). Die alte bleibt bestehen.
- 💡 Das Zusammenführen in den Hauptstand (Merge) entscheidest du.
- 💡 GitHub zeigt eine HTML-Datei nur als Code an. Zum Spielen: „Code“ → „Download ZIP“, entpacken, `index.html` doppelklicken. Oder GitHub Pages einschalten.

### Kosten und Kontingent

- 📌 Für Bild- und Stimmen-Dienste gilt eine Obergrenze pro Projekt. Beim Flugsimulator waren es 50 Credits, beim Ego-Shooter 100.
- 💡 Vor dem Erzeugen den Preis prüfen und den Verbrauch mitzählen.
- 📌 Wird es zu viel: aufhören, den Stand sichern und eine Aufgabenliste zum Weitermachen schreiben.

---

## 4. Testen

### Immer prüfen

- [ ] Die Datei öffnet sich per Doppelklick.
- [ ] Die Browser-Konsole (F12) zeigt keine roten Fehler.
- [ ] Die neue Funktion geht, auch wenn man sie falsch bedient.
- [ ] Die alten Funktionen gehen noch.
- [ ] Nach dem Neuladen ist der Spielstand noch da.
- [ ] Ein **alter** Spielstand lässt sich noch laden.
- [ ] Bei Lern-Apps und Handy-Spielen: schmaler Bildschirm, Hoch- und Querformat.

### Bei Spielen zusätzlich

- [ ] Man kann nirgends stecken bleiben. Treppen, Seile und Ausstiege einzeln ablaufen.
- [ ] Jedes Ziel ist erreichbar.
- [ ] Die Kamera geht nicht durch Wände.

### Bei Lern-Apps zusätzlich

- [ ] Jede Aufgabe ist lösbar.
- [ ] Die Lösungen sind mit einem zweiten, getrennten Rechenweg überprüft.

### Was ein automatischer Test nicht zeigt

💡 Klang, Spielgefühl, Schwierigkeit und echte Geschwindigkeit. Dafür muss ein Mensch spielen.
Im Bericht gehört das unter „nicht geprüft“.

### Schnelltest für Endo Craft

Braucht Node.js und Playwright. Er lädt das Spiel, setzt einen Goldblock, lädt neu und prüft, ob der Block noch da ist.
Als `schnelltest.cjs` neben `index.html` speichern und mit `node schnelltest.cjs` starten.

```js
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });

  // Ohne Internet im Test-Browser: THREE_FILE=pfad/zu/three.module.js setzen
  if (process.env.THREE_FILE) {
    await page.route('**/three.module.js', r => r.fulfill({
      path: process.env.THREE_FILE, contentType: 'text/javascript',
      headers: { 'access-control-allow-origin': '*' },
    }));
  }
  const ready = () => page.waitForFunction(() => window.__endo, null, { timeout: 60000 });

  await page.goto('file://' + path.resolve('index.html'));
  await ready();
  const pos = await page.evaluate(() => {
    const g = window.__endo, p = g.player.pos;
    const at = [Math.floor(p.x) + 3, Math.floor(p.y) + 3, Math.floor(p.z)];
    g.setBlock(...at, g.B.gold);
    return at;
  });
  await page.reload(); // speichert beim Verlassen der Seite
  await ready();
  const kept = await page.evaluate(at => window.__endo.getBlock(...at) === window.__endo.B.gold, pos);

  console.log('Spielstand bleibt erhalten:', kept ? 'ja' : 'NEIN');
  console.log('Fehler:', errors.length ? errors : 'keine');
  await browser.close();
  process.exit(kept && !errors.length ? 0 : 1);
})();
```

---

## 5. Endo Craft im Detail

### Technik

- Alles steht in `index.html`. Die 3D-Bibliothek Three.js (Version 0.160.0) kommt aus dem Internet.
  💡 Deshalb braucht das Spiel beim Laden **eine Internetverbindung**.
- Alle Block-Texturen malt der Code selbst, 16 × 16 Pixel.
- In der Browser-Konsole hilft `__endo`, zum Beispiel `__endo.player.pos`.

### Wo steht was?

Suche in `index.html` nach der Nummer mit Punkt und Titel, zum Beispiel `17. FACTS BLOCK`.

| Nr. | Abschnitt | Nr. | Abschnitt |
|---|---|---|---|
| 1 | Einstellungen | 12 / 12b | Skins / King Endo und Kamera |
| 2 | Hilfsfunktionen | 13 | Oberfläche und Inventar |
| 3 | Blöcke | 14 | Speichern und Laden |
| 4 | Texturen | 15 | Zug |
| 5 | Weltdaten und Licht | 16 | Einwohner und Gespräche |
| 6 | Welt erzeugen | 16b | Royal Residence |
| 7 | Chunks zeichnen | 16c | Flagge |
| 8 | Himmel und Wolken | 16d | Armee, Jets, Helikopter |
| 9 | Spieler und Physik | 17 | Facts Block |
| 10 | Bauen und Abbauen | 18 | Eingabe (Tasten, Maus) |
| 11 | Hand | 19 | Hauptschleife und Start |

### Regeln der Spielwelt

- 📌 Du bist **King Endo**, ein friedlicher König. Nicht mehr „President“.
- 📌 Keine Waffen, keine Kämpfe, keine Feinde. Auch die Armee ist friedlich.
- 📌 Die Flagge ist ein eigener Entwurf, nicht die eines echten Landes.
- 📌 Kein Kreativmodus: Das Inventar beginnt leer, ein Stapel fasst höchstens 64, und man baut nur mit dem, was man hat.
- 📌 Die königlichen Wachen bewegen sich nicht und sagen nur „God save the King!“.

### Rezepte

**Neuer Fakt** (Abschnitt 17): eine Zeile in die Liste `FACTS`. Spieldaten kommen aus `g`.

```js
g => `You broke ${g.broken} blocks and are still 0% smarter.`,
```

**Neuer Spruch** (Abschnitt 16): einen Text in die passende Gruppe von `LINES` einfügen.

**Neuer Beruf** (Abschnitt 16): eine Zeile in `JOBS` **und** den Namen in `JOBS_BY_KIND` eintragen, sonst bekommt ihn niemand.
`want` ist die kleine Aufgabe: welcher Block und wie viele. `null` heisst keine Aufgabe.

```js
'Beekeeper': { greet: 'The bees say hello!', how: 'Buzzing!', want: ['flower_yellow', 3] },
```

**Neuer Block** (Abschnitte 3 und 4):

1. `defBlock(...)` **ganz am Ende** der Blockliste einfügen.
2. Mit `tile(...)` eine Textur malen, bei den anderen Texturen und vor `FACE_TILE`.

```js
defBlock('wool_pink', { label: 'Pink Wool', all: 'wool_pink', hard: 0.4 });
tile('wool_pink', paintWool(0xe88ab8));
```

> ⚠️ Blöcke nie dazwischen einfügen, umsortieren oder löschen. Der Spielstand merkt sich nur die Nummer des Blocks.
> Verschiebt sich die Nummer, wird in alten Spielständen zum Beispiel aus Brettern plötzlich ein anderer Block.

**Neue Taste** (Abschnitt 18): im `keydown`-Teil eintragen und **auch auf dem Startbildschirm** in der Liste `controls` ergänzen.
Schon belegt sind: W A S D, Leertaste, Shift, Strg, E, F, N, R, V und 1–9.

### Wenn sich die Welt ändert

💡 Gespeichert werden nur deine Änderungen, nicht die ganze Welt. Sie werden beim Laden über die neue Welt gelegt.
Nach einem Umbau der Welt können deshalb alte Blöcke mitten in neuen Gebäuden stehen.
Dann einmal **„Reset world“** auf dem Startbildschirm drücken. Achtung: Das löscht den Spielstand.

---

## 6. Vorlage für neue Aufträge

Deine Aufträge mit nummerierten Punkten haben gut funktioniert. Zum Kopieren:

```text
Ändere mein bestehendes Projekt [Name] ([Datei]).
Alles, was schon geht, muss weiter gehen. Es bleibt EINE HTML-Datei.

Mach die Schritte der Reihe nach und teste nach jedem Schritt:
1. [Was soll passieren? Welche Taste? Was sieht man?]
2. [...]

Nicht erlaubt: [z. B. originale Minecraft-Grafiken, Waffen]
Aussehen: [Beschreibung oder Bild anhängen]
Geräte: [Computer / iPad / Handy]
Höchstens [Zahl] Credits für Bilder und Stimmen.

Wenn etwas unklar ist, frag mich.
Erkläre am Schluss einfach, was neu ist, welche Tasten es gibt
und was du nicht testen konntest.
```

**Bei Fehlern hilft am meisten:** Wo bist du? Was hast du gemacht? Was ist passiert? Was hättest du erwartet?

---

## 7. Checkliste vor dem Abgeben

- [ ] Alle Punkte des Auftrags sind erledigt oder als offen genannt.
- [ ] Alle passenden Tests aus Teil 4 sind gemacht.
- [ ] Neue Tasten stehen auf dem Startbildschirm.
- [ ] Neue Blöcke stehen am Ende der Liste.
- [ ] Keine fremden Grafiken, Töne oder Logos.
- [ ] Keine Passwörter, Schlüssel oder privaten Daten im Code.
- [ ] Commit gemacht und hochgeladen, Branch genannt.
- [ ] Kurzer Bericht: neu, Tasten, nicht geprüft.

---

*Stand: 28. Dezember 2026. Grundlage: Cloud-Chats zu Endo Craft, Murmels Gipfelsturm, Flugsimulator, Ego-Shooter,
BUNW-Lernapp, Vokabeltrainer, Notenrechner, To-do-Liste und FocusTrack, dazu der Code und die Commits in diesem Repository.
Lange Chats wurden in Auszügen ausgewertet. Chats, die auf dem eigenen Computer liefen, sind nicht enthalten.*
