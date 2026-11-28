# Rosentau


Modernes, barrierearmes Redesign der Website rosentau.ch als statische Website
(kein CMS, keine externen Abhängigkeiten, keine Tracker). Alle Inhalte wurden
1:1 von der bisherigen WordPress-Website übernommen.

## Projektstruktur

```
rosentau-redesign/
├── build.py            # Generator: rendert alle HTML-Seiten aus dem Template
├── content.py          # wiederverwendbare Inhalte (News, Team, Status, Karten)
├── pages_a.py          # Seiteninhalte A: Start, Wohnen, Villa, Magnolia, Viva, Atelier 5B
├── pages_b.py          # Seiteninhalte B: Verein, Aktuelles, Team, Kontakt, Spenden, Stellen, Downloads
├── pages_c.py          # Seiteninhalte C: Impressum, Datenschutz, Cookie-Richtlinie
├── assets/
│   ├── styles.css      # Design-System (Light/Dark, responsive, WCAG-fokussiert)
│   ├── main.js         # Menü, Dark Mode, Schriftgrösse, IBAN-Copy, Formular
│   └── favicon.svg     # Rose-Logo
└── *.html              # generierte Seiten (18 Stück)
```

## Lokal testen

```bash
cd rosentau-redesign
python3 build.py                 # Seiten (neu) generieren
python3 -m http.server 8000      # lokal aufrufen: http://localhost:8000
```

## Design-Entscheidungen (angepasst an eine soziale Einrichtung)

- **Warm & menschlich:** Rosé/Taupe-Palette passend zum Namen «Rosentau»,
  weiche Karten, grosse, gut lesbare Schrift (Basis 18 px, System-Fonts –
  keine externen Schriftarten aus Datenschutzgründen).
- **Barrierefreiheit:** Skip-Link, semantische Landmarks, `aria-current` in der
  Navigation, sichtbare Fokus-Styles, Kontraste ≥ 4.5:1, Touch-Ziele ≥ 44 px,
  `prefers-reduced-motion`, Screenreader-freundliche Badges.
- **Bedienhilfen in der Kopfzeile:** Schriftgrösse (A− / A / A+, wird in
  `localStorage` gespeichert) und Dark-Mode-Umschalter.
- **Schneller Überblick:** Status-Leiste (Wohnen 31 Plätze / Beschäftigung
  26 Plätze / Zivildienststelle frei) direkt auf der Startseite.
- **Spenden prominent:** Eigene Seite mit IBAN (Copy-Button) und TWINT-Button.

## Migrationshinweise (Umstieg von WordPress)

1. **Bilder:** Bereits verdrahtet – die vorhandenen Fotos aus `img/`
   (Start, Villa, Magnolia, Viva, Logos) werden in `pages_a.py` /
   `content.py` referenziert. Weitere Fotos aus `wp-content/uploads/`
   nach `img/` legen und in den Galerien ergänzen.
2. **Spenden:** Verwendet den bestehenden RaiseNow-Link
   `https://donate.raisenow.io/kpvtd` (TWINT/Karte) plus IBAN mit
   Kopier-Button.
3. **Kontaktformular:** aktuell mailto-basiert (öffnet das E-Mail-Programm).
   Bei Bedarf durch Formular-Dienst (z.B. Formspree) oder WP-Plugin ersetzen.
4. **Beiträge:** Die 23 «Aktuelles»-Beiträge sind als Karten mit Auszug und
   Link zur Original-Seite umgesetzt; für eine vollständige Migration alle
   Beiträge einzeln übernehmen (`content.py`, Liste `NEWS`).
5. **Rechtliches:** Datenschutzerklärung wurde inhaltlich übernommen – vor dem
   Go-Live den vollständigen WP-Text 1:1 gegenprüfen.
6. **Hosting:**beliebiges statisches Hosting (z.B. Infomaniak, Netlify,
   eigener Server); nur `*.html` + `assets/` hochladen.
