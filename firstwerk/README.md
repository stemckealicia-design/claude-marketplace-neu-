# FIRSTWERK

Website für einen fiktiven Dachdecker-Meisterbetrieb. Statisches HTML, CSS und JavaScript, ohne Abhängigkeiten.

## Ansehen

```bash
cd firstwerk
python3 -m http.server 8000   # http://localhost:8000
```

## Ändern

- Startseite: `src/index.html`
- Leistungsseiten, Kopf, Fuß, Rechtstexte: `build.mjs`
- Danach `node build.mjs` ausführen, das schreibt die HTML-Dateien neu.
- Gestaltung: `css/style.css`, Verhalten: `js/main.js`, Regeln der Marke: `DESIGN.md`

## Bilder

Alle Häuser und Dächer sind eigene 3D-Modelle, gerendert mit Blender (Cycles). Skripte und Ablauf liegen in `3d/`.

## Vor einer echten Veröffentlichung

- Telefon und E-Mail sind Platzhalter (`030 555 000`, `dach@firstwerk.example`).
- Das Formular prüft Eingaben, versendet aber nichts. Es braucht einen Empfänger.
- Impressum und Datenschutz enthalten nur Platzhalter.
- `og:image` braucht die vollständige Adresse der späteren Domain.
