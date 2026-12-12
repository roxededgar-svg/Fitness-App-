---
name: video
description: Erstellt aus einem einzigen Satz ein fertiges, animiertes Erklärvideo (MP4, hochkant 1080x1920, ~20–35 s, mit Musik) – ganz ohne Bilder vom Nutzer. Verwenden, wenn der Nutzer `/video <Thema>` schreibt oder ein kurzes Erklär-/Animationsvideo zu einem Thema möchte (z. B. "wie wird eine Tankstelle gebaut", "berühmter Banküberfall", "warum ist der Himmel blau").
argument-hint: <Thema in einem Satz>
---

# /video – ein Satz rein, fertiges Erklärvideo raus

Das Video ist **keine KI-Filmgenerierung**, sondern eine in Code gezeichnete Animation
(Canvas), die Bild für Bild mit Playwright aufgenommen und mit ffmpeg zu einer MP4 gemacht wird.
Alle Werkzeuge liegen in diesem Ordner:

| Datei | Zweck |
|---|---|
| `template.html` | Vorlage: Titel, Fortschrittsbalken, Untertitel, Abspann, Zeichen-Helfer (2D + Isometrie). Nur `CFG` und `drawScene(t)` ändern. |
| `preview.sh` | Kontaktbogen aus Einzelbildern zu bestimmten Zeitpunkten (zum Prüfen). |
| `make.sh` | Rendert das ganze Video inkl. Musik zu MP4. |
| `render.cjs`, `music.py` | Werden von den Skripten benutzt. |

Beispiele fertiger Videos mit Quellcode: `videos/tankstelle/scene.html` (Isometrie, Bauablauf)
und `videos/nizza/scene.html` (2D-Querschnitt + Szenenwechsel) im Repository-Wurzelordner.
Vor dem ersten eigenen Video eines davon lesen – das spart viel Zeit.

## Ablauf

1. **Thema klären – nicht nachfragen.** Der Nutzer will ohne Rückfragen ein Video. Ist das Thema
   offen ("einer der bekanntesten Banküberfälle"), selbst ein gut passendes, bekanntes Beispiel
   wählen und im Ergebnis sagen, welches.
2. **Fakten.** Wenn eine Websuche verfügbar ist, die Kernfakten kurz prüfen. Nur Fakten verwenden,
   bei denen du sicher bist; unsichere Zahlen runden oder weglassen ("viele Millionen", "über Wochen").
   Im Abschlusstext ehrlich sagen, was nicht geprüft wurde.
3. **Drehbuch (4–6 Schritte).** Pro Schritt: kurzer Titel (≤ 24 Zeichen), Erklärung in 1–2 Zeilen
   (≤ ~38 Zeichen pro Zeile, einfache Sprache, Deutsch), und **eine** klar sichtbare Veränderung in
   der Szene. Aufbau: Intro (2,5–3 s) → Schritte (je 3–5 s) → Abspann (~3,5 s). Gesamt 20–35 s.
4. **Szene bauen.** Arbeitsordner im Scratchpad anlegen, `template.html` als `scene.html`
   hineinkopieren, `CFG` ausfüllen und `drawScene(t)` schreiben.
   - **Isometrie** (`box`, `yRect`, `xRect`, `yText`) für Bauwerke, Städte, Maschinen, Abläufe
     "von leer bis fertig". `card: false`.
   - **2D-Querschnitt** (`rect`, `rr`, `circle`, `figure`, `pathPoint`) für Geschichten, Unterirdisches,
     Wege, Körper/Natur-Erklärungen. `card: true` und eigenen Hintergrund in die Karte zeichnen.
   - Szenenwechsel: zwei Funktionen `sceneA(t)`/`sceneB(t)` und mit `prog()` überblenden.
   - Alles **nur aus `t` berechnen** (kein `Math.random()`, kein gespeicherter Zustand).
   - Bewegung = Spaß: wachsen lassen (`easeOut`), "ploppen" (`backOut`), Figuren laufen
     (`figure(..., walk = t*12)`), Staub/Funken, leichte Kamerafahrt.
   - Szene im Bereich y 330–950 halten, Titel- und Untertitelzonen frei lassen.
5. **Vorschau prüfen** – immer vor dem vollen Rendern:
   ```bash
   bash .claude/skills/video/preview.sh <ordner>/scene.html <ordner>/sheet.jpg 1.5,5,9,13,17,21,25
   ```
   Den Kontaktbogen mit dem Read-Werkzeug ansehen. Prüfen: Ist jeder Schritt sofort verständlich?
   Überlappt etwas Text? Ist etwas zu klein, zu dunkel, falsch verdeckt? Korrigieren, erneut prüfen.
   Ein `SEITENFEHLER` in der Ausgabe ist ein JavaScript-Fehler – zuerst beheben.
6. **Rendern** (dauert ca. 1–2 Minuten):
   ```bash
   bash .claude/skills/video/make.sh <ordner>/scene.html videos/<thema-slug>/<thema-slug>.mp4 <ordner>/work
   ```
   Danach `scene.html` mit nach `videos/<thema-slug>/` kopieren, damit das Video später änderbar ist.
7. **Abgeben:** Die MP4 mit SendUserFile (`display: "render"`) schicken, committen und auf den
   aktuellen Arbeitszweig pushen (sonst geht sie verloren, wenn die Session endet).
   Kurz auf Deutsch zusammenfassen: Thema, Länge, die Schritte, ungeprüfte Fakten, und
   anbieten, Tempo/Farben/Texte zu ändern.

## Stil (einheitlich halten)

- Dunkler Hintergrund, Akzentfarbe Orange `#ff6a2b`, Schrift Inter, weiße Titel.
- Titel als Frage oder Schlagzeile, ein Schlüsselwort orange (`*Wort*` in `CFG.title`).
- Freundliche, flache Formen ohne Umrisslinien; Licht von links oben (`box` schattiert automatisch).

## Grenzen

- Keine echten Logos, Marken oder Gesichter nachzeichnen; Firmen nur allgemein ("BANK").
- Keine Anleitungen, die bei Straftaten oder Gefahren tatsächlich helfen. Historische Ereignisse
  erzählen, aber ohne verwertbare Details, sachlich und ohne Verherrlichung.
- Keine Gewalt- oder Schockbilder; das Publikum kann Kinder und Großeltern einschließen.
- Musik wird von `music.py` selbst erzeugt (keine fremden Songs).
