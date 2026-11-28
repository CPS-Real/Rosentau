#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut die statische Redesign-Website des Verein Rosentau.

Aufruf:  python3 build.py
Ergebnis: eine HTML-Datei pro Seite im Projektverzeichnis.
Alle Inhalte entsprechen 1:1 der bisherigen Website rosentau.ch.
"""
from pathlib import Path

from pages_a import PAGES as PAGES_A
from pages_b import PAGES as PAGES_B
from pages_c import PAGES as PAGES_C

ROOT = Path(__file__).resolve().parent

NAV = [
    ("index.html", "Start", "home"),
    ("wohnen.html", "Wohnen", "wohnen"),
    ("atelier-5b.html", "Atelier 5B", "atelier"),
    ("verein.html", "Verein", "verein"),
    ("aktuelles.html", "Aktuelles", "aktuelles"),
    ("team.html", "Team", "team"),
    ("kontakt.html", "Kontakt", "kontakt"),
]

LOGO = """
<svg class="logo" viewBox="0 0 48 48" role="img" aria-label="Rosentau – Rose mit Tau">
  <g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" style="color:var(--primary)">
    <circle cx="24" cy="17" r="4.2"/>
    <path d="M24 8.2c4.4 0 7.6 3.2 7.6 7 0 1.5-.5 2.9-1.4 4"/>
    <path d="M15.2 21.5c.6 3.4 3.5 5.9 7 6.3"/>
    <path d="M32.4 12.4c-1.2-2.4-3.6-4-6.4-4"/>
    <path d="M24 25.5V40"/>
  </g>
  <path d="M24 33c-4.6 0-8-2.9-8-7 4 0 7.2 2.1 8 7z" fill="var(--ok)"/>
</svg>
"""

TEMPLATE = """<!doctype html>
<html lang="de" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%TITLE%% – Verein Rosentau</title>
<meta name="description" content="%%DESCRIPTION%%">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/styles.css">
<script src="assets/main.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Zum Inhalt springen</a>

<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html"><img class="brand-logo" src="img/logo.jpg" alt="Verein Rosentau – Logo"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span class="bars" aria-hidden="true"></span> Menü
    </button>
    <nav id="site-nav" aria-label="Hauptnavigation">
      <ul>
%%NAV%%
        <li><a class="nav-cta" href="spenden.html">Spenden</a></li>
      </ul>
    </nav>
    <div class="a11y-tools">
      <div class="font-size" role="group" aria-label="Schriftgrösse anpassen">
        <button type="button" data-fs="-1" aria-label="Schrift kleiner">A−</button>
        <button type="button" data-fs="0" aria-label="Schriftgrösse zurücksetzen">A</button>
        <button type="button" data-fs="1" aria-label="Schrift grösser">A+</button>
      </div>
      <button class="theme-toggle" type="button" aria-pressed="false" aria-label="Zum dunklen Modus wechseln">🌙</button>
    </div>
  </div>
</header>

<main id="main">
%%BODY%%
</main>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h2>Verein Rosentau</h2>
        <address>
          Hauptstrasse 32<br>
          CH-4552 Derendingen<br>
          Schweiz<br><br>
          Tel.: <a href="tel:+41326826843">032 682 68 43</a><br>
          Fax: 032 530 03 24<br>
          <a href="mailto:info@rosentau.ch">info@rosentau.ch</a>
        </address>
      </div>
      <div>
        <h2>Angebote</h2>
        <ul>
          <li><a href="wohnheim-villa.html">Wohnheim Villa Rosentau</a></li>
          <li><a href="haus-magnolia.html">Haus Magnolia, Balsthal</a></li>
          <li><a href="aussenwohngruppe-viva.html">Aussenwohngruppe Viva</a></li>
          <li><a href="atelier-5b.html">Tagesstätte Atelier 5B</a></li>
        </ul>
      </div>
      <div>
        <h2>Verein</h2>
        <ul>
          <li><a href="verein.html">Leitbild &amp; Konzept</a></li>
          <li><a href="team.html">Mitarbeiter*innen</a></li>
          <li><a href="aktuelles.html">Aktuelles</a></li>
          <li><a href="downloads.html">Downloads</a></li>
          <li><a href="stellen.html">Stellen, Praktikum &amp; Zivildienst</a></li>
          <li><a href="spenden.html">Spenden</a></li>
        </ul>
      </div>
      <div>
        <h2>Rechtliches</h2>
        <ul>
          <li><a href="impressum.html">Impressum</a></li>
          <li><a href="datenschutz.html">Datenschutzerklärung</a></li>
          <li><a href="cookie-richtlinie.html">Cookie-Richtlinie</a></li>
          <li><a href="kontakt.html">Kontakt</a></li>
        </ul>
      </div>
    </div>
    <div class="partner-logos">
      <span>Unsere Produkte sind auch erhältlich bei:</span>
      <a href="https://heimart.ch"><img src="img/heimart.png" alt="HeimArt Laden Solothurn"></a>
      <span>Mitglied bei:</span>
      <a href="https://www.insos.ch"><img src="img/insos.jpg" alt="INSOS – Verband sozialer Einrichtungen"></a>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Verein Rosentau – Sozialtherapeutische Wohngemeinschaften und Tagesstätte</span>
      <span>Barrierefrei: Schriftgrösse und Kontrast lassen sich oben anpassen.</span>
    </div>
  </div>
</footer>

</body>
</html>
"""


def nav_html(active_key):
    items = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == active_key else ""
        items.append(f'        <li><a href="{href}"{current}>{label}</a></li>')
    return "\n".join(items)


def render(filename, title, description, body, active_key):
    html = (
        TEMPLATE
        .replace("%%TITLE%%", title)
        .replace("%%DESCRIPTION%%", description)
        .replace("%%NAV%%", nav_html(active_key))
        .replace("%%BODY%%", body.strip())
    )
    (ROOT / filename).write_text(html, encoding="utf-8")
    print(f"  wrote {filename}")


def main():
    pages = {}
    pages.update(PAGES_A)
    pages.update(PAGES_B)
    pages.update(PAGES_C)
    print("Baue Website …")
    for filename, (title, nav_key, description, body) in pages.items():
        render(filename, title, description, body, nav_key)
    print(f"Fertig: {len(pages)} Seiten.")


if __name__ == "__main__":
    main()
