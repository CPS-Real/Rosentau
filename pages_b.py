# -*- coding: utf-8 -*-
"""Seiteninhalte Teil B: Verein, Aktuelles, Team, Kontakt, Spenden, Stellen, Downloads, Rechtliches."""
from content import NEWS, CATEGORIES, TEAM_WOHN, TEAM_ATELIER, news_card, person_card

PAGES = {}

PAGES["verein.html"] = ("Verein & Leitbild", "verein",
    "Verein Rosentau: Rechtsform, Zertifizierung, Leitbild, Leitstern und Leitsätze.",
    """
<div class="container">
  <header class="page-head">
    <h1>Allgemein</h1>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <h2>Rechtsform und Trägerschaft</h2>
    <p>Die sozialtherapeutischen Wohngruppen werden von dem gemeinnützig anerkannten Verein Rosentau geführt und stehen unter Aufsicht des Amtes für Gesellschaft und Soziales (AGS) des Kanton Solothurn.</p>
    <p>Alle Wohngruppen werden politisch, konfessionell und ideologisch neutral geführt.</p>

    <h2>Zertifizierung und Wege zur Qualität</h2>
    <p>Der <em>Verein Rosentau</em> hat sich für ein zweistufiges Zertifizierungsverfahren entschieden. Im Herbst 2010 hat die zuständige Aufsichtsstelle des Kantons Solothurn die Einrichtungen nach den IVSE–Kriterien geprüft und anerkannt.</p>
    <p>Das SQS «BSV/IV2000» wurde Ende 2011 erfüllt.</p>
    <p>2012 – 2016 wurde der <em>Verein Rosentau</em> nach Wege zur Qualität zertifiziert. Seit 2017 finden jährliche Evaluationen statt.</p>
    <p>Die prüfende Institution ist die Confidentia, eine Gesellschaft zur Förderung Institutioneller Eigenverantwortung.</p>

    <h2>Leitbild und Gesamtkonzept</h2>
    <p>Der <em>Verein Rosentau</em> bietet als sozialtherapeutische Institution psychisch eingeschränkten Menschen in schwierigen Lebenssituationen ein Zuhause und eine ihren Fähigkeiten angemessene Lebensform. Personen in Lebenskrisen werden vom Team begleitet und im Sinne einer Rehabilitation auf die Rückkehr in ein eigenständiges Leben vorbereitet. Die Betreuung wird – unter Berücksichtigung des persönlichen Freiraumes – den individuellen Bedürfnissen und Möglichkeiten der BewohnerInnen angepasst. Sie werden zur Selbstständigkeit angehalten und sollten Verantwortung für das soziale Zusammenleben und eine aktive Alltagsgestaltung übernehmen können.</p>
    <p>Unser Leitbild sowie Betriebs- und Betreuungskonzept im PDF Format ist hier zum herunterladen erhältlich:</p>
    <div class="pdf-list">
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2025/05/Betriebskonzept-Stand-05-2025.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Betriebskonzept</strong><span>Stand 05-2025 · PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2025/05/Betreuungskonzept-Stand-05-2025.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Betreuungskonzept</strong><span>Stand 05-2025 · PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2024/06/Unser-Leitbild-Stand-05-2025.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Unser Leitbild</strong><span>Stand 05-2025 · PDF</span></span>
      </a>
    </div>

    <h2>Leitstern und Leitsätze</h2>
    <blockquote class="quote">
      <p>Gemeinsam schaffen wir ein Lebensbiotop als Boden für Sein, Entwicklung und Blühen. Dies ist unser Beitrag für eine vielfältige Gesellschaft, die mit dem Zauber des Lebens in Berührung ist.</p>
      <cite>Unser Leitstern</cite>
    </blockquote>
    <div class="def-list" style="margin-top:1.2rem">
      <div class="def-card">
        <h3>Resilienz</h3>
        <p>Wir stärken die Selbstverantwortung für die Herausforderungen, die sich uns stellen – kreativ, optimistisch und mit einer Portion Humor entwickeln wir Perspektiven.</p>
        <p style="font-size:0.85rem">Aus unseren Leitsätzen – Leitsatz 1</p>
      </div>
      <div class="def-card">
        <h3>Recovery</h3>
        <p>Mit unserer Präsenz schaffen wir Boden und Zuversicht, sich mit den eigenen Lebensthemen auseinanderzusetzen. So kann wieder ein Zugang zum eigenen Können und Wollen gewonnen werden als Ausgangspunkt für den ganz persönlichen, möglichst selbstbestimmten Weg.</p>
        <p style="font-size:0.85rem">Aus unseren Leitsätzen – Leitsatz 2</p>
      </div>
      <div class="def-card">
        <h3>Attraktiver Arbeitsplatz</h3>
        <p>Wir bieten die Möglichkeit, dass sich die Mitarbeitenden als ganze Menschen einbringen können und so zur persönlichen Weiterentwicklung wie auch zum Erfolg unserer gemeinsamen Aufgabe beitragen.</p>
        <p style="font-size:0.85rem">Aus unseren Leitsätzen – Leitsatz 3</p>
      </div>
    </div>

    <h2>Galerie der alten Villa</h2>
    <div class="gallery-grid">
      <div class="gallery-tile">Aussenansicht</div>
      <div class="gallery-tile">Garten</div>
      <div class="gallery-tile">Eingangsbereich</div>
      <div class="gallery-tile">Essbereich</div>
    </div>
  </section>
</div>
""")

PAGES["aktuelles.html"] = ("Aktuelles", "aktuelles",
    "Aktuelles aus dem Verein Rosentau: Atelier 5B, Villa, Haus Magnolia, Viva, Ausflüge und Festivitäten.",
    """
<div class="container">
  <header class="page-head">
    <h1>Aktuelles</h1>
  </header>
  <section class="section" style="padding-top:1rem">
    <div class="grid">
""" + "".join(news_card(*n) for n in NEWS) + """
    </div>
    <h2 style="margin-top:2.5rem">Kategorien</h2>
    <div class="chips">
""" + "".join(f'<span class="chip">{c}</span>' for c in CATEGORIES) + """
    </div>
  </section>
</div>
""")

PAGES["team.html"] = ("Mitarbeiter*innen", "team",
    "Das Team des Verein Rosentau: Wohnheime Villa, Viva und Haus Magnolia sowie Tagesstätte Atelier 5B.",
    """
<div class="container">
  <header class="page-head">
    <h1>Mitarbeiter*innen</h1>
  </header>
  <section class="section" style="padding-top:1rem">
    <blockquote class="quote">
      <p><strong>Attraktiver Arbeitsplatz:</strong> Wir bieten die Möglichkeit, dass sich die Mitarbeitenden als ganze Menschen einbringen können und so zur persönlichen Weiterentwicklung wie auch zum Erfolg unserer gemeinsamen Aufgabe beitragen.</p>
      <cite>Aus unseren Leitsätzen – Leitsatz 3</cite>
    </blockquote>

    <h2 style="margin-top:2.5rem">In den Wohnheimen – Villa, Viva und Haus Magnolia</h2>
    <div class="grid">
""" + "".join(person_card(n, r) for n, r in TEAM_WOHN) + """
    </div>

    <h2 style="margin-top:2.5rem">In der Tagesstätte – Atelier 5B</h2>
    <div class="grid">
""" + "".join(person_card(n, r, m) for n, r, m in TEAM_ATELIER) + """
    </div>
  </section>
</div>
""")

PAGES["kontakt.html"] = ("Kontakt", "kontakt",
    "Kontakt zum Verein Rosentau: Anfrageformular, Anschrift und Lagepläne der Standorte.",
    """
<div class="container">
  <header class="page-head">
    <h1>Kontakt</h1>
  </header>
  <section class="section" style="padding-top:1rem">
    <div class="grid grid-2">
      <div>
        <h2>Anfrageformular</h2>
        <form id="kontakt-form" class="form-grid" novalidate>
          <div class="field">
            <label for="f-name">Ihr Name <span class="req" aria-hidden="true">*</span></label>
            <input id="f-name" name="name" type="text" required autocomplete="name">
          </div>
          <div class="field">
            <label for="f-email">Ihre E-Mail-Adresse <span class="req" aria-hidden="true">*</span></label>
            <input id="f-email" name="email" type="email" required autocomplete="email">
          </div>
          <div class="field field--full">
            <label for="f-betreff">Betreff</label>
            <input id="f-betreff" name="betreff" type="text">
          </div>
          <div class="field field--full">
            <label for="f-nachricht">Ihre Nachricht <span class="req" aria-hidden="true">*</span></label>
            <textarea id="f-nachricht" name="nachricht" required></textarea>
          </div>
          <div class="field--full">
            <button class="btn btn--primary" type="submit">Nachricht senden</button>
            <p class="form-note">Das Formular öffnet Ihr E-Mail-Programm mit einer fertig adressierten Nachricht an info@rosentau.ch.</p>
            <p class="form-status" id="form-status" role="status" aria-live="polite"></p>
          </div>
        </form>
      </div>
      <div>
        <h2>Unsere Anschrift</h2>
        <div class="card address-card">
          <address>
            <strong>Verein Rosentau</strong><br>
            Hauptstrasse 32<br>
            CH-4552 Derendingen<br><br>
            Tel.: <a href="tel:+41326826843">032 682 68 43</a><br>
            Fax: 032 530 03 24<br>
            <a href="mailto:info@rosentau.ch">info@rosentau.ch</a>
          </address>
        </div>
      </div>
    </div>

    <h2 style="margin-top:2.5rem">Lagepläne</h2>
    <div class="grid grid-3">
      <div class="card">
        <h3>Lageplan Wohnheim Villa</h3>
        <p>Hauptstrasse 32, 4552 Derendingen</p>
        <a class="card-link" href="https://www.openstreetmap.org/search?query=Hauptstrasse%2032%2C%204552%20Derendingen">Auf OpenStreetMap öffnen</a>
      </div>
      <div class="card">
        <h3>Lageplan Haus Magnolia</h3>
        <p>Gerstenackerweg 6, 4710 Balsthal</p>
        <a class="card-link" href="https://www.openstreetmap.org/search?query=Gerstenackerweg%206%2C%204710%20Balsthal">Auf OpenStreetMap öffnen</a>
      </div>
      <div class="card">
        <h3>Lageplan Atelier 5B und Wohnschule Viva</h3>
        <p>Bahnhofstrasse 15, 4552 Derendingen</p>
        <a class="card-link" href="https://www.openstreetmap.org/search?query=Bahnhofstrasse%2015%2C%204552%20Derendingen">Auf OpenStreetMap öffnen</a>
      </div>
    </div>
  </section>
</div>
""")

PAGES["spenden.html"] = ("Spenden", None,
    "Spenden an den Verein Rosentau: IBAN CH55 0079 0016 2471 0232 5 (Stichwort «Spende») oder per TWINT.",
    """
<div class="container">
  <header class="page-head">
    <h1>Spenden</h1>
    <p class="lead">Ihre Spende kommt direkt unseren Bewohner*innen und Teilnehmenden zugute. Herzlichen Dank!</p>
  </header>
  <section class="section" style="padding-top:1rem">
    <div class="grid grid-2">
      <div class="card">
        <h2>Direktüberweisung</h2>
        <p>Wir freuen uns über eine direkte Spende auf das Konto unter der IBAN mit dem Stichwort «Spende»:</p>
        <div class="iban-box">
          <code>IBAN CH55 0079 0016 2471 0232 5</code>
          <button class="copy-btn" type="button" data-copy-iban="CH55 0079 0016 2471 0232 5">IBAN kopieren</button>
        </div>
        <p style="margin-top:0.8rem"><strong>Stichwort: «Spende»</strong></p>
      </div>
      <div class="card">
        <h2>TWINT &amp; Online-Spende</h2>
        <p>Oder nutzen Sie den Spenden-Button für eine TWINT-, Karten- oder Online-Spende über RaiseNow:</p>
        <div class="btn-row">
          <a class="btn btn--primary" href="https://donate.raisenow.io/kpvtd">Spenden</a>
        </div>
        <p class="form-note">Sichere Online-Spende an den Verein Rosentau, Derendingen (TWINT, Kreditkarte und mehr).</p>
      </div>
    </div>
  </section>
</div>
""")

PAGES["zivildienst.html"] = ("Zivildienst", None,
    "Zivildienst im Verein Rosentau – aktuell ist eine Zivildienststelle frei.",
    """
<div class="container">
  <header class="page-head">
    <div class="page-band"><img src="img/zivildienst.png" alt="Zivildienst im Verein Rosentau"></div>
    <h1>Zivildienst im Verein Rosentau</h1>
    <p class="lead"><span class="badge badge--ok">Zivildienststelle frei</span></p>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <p>Der Verein Rosentau bietet drei Zivildienstleistenden die Möglichkeit, bei uns ihren Einsatz abzuleisten. Vorrangig in unserer Tagesstätte Atelier 5B werden die Zivis eingesetzt und können hier Erfahrungen sammeln, indem sie am Tagesablauf teilnehmen. Dies beinhaltet, zusätzlich zu unseren Mitarbeitern, in den verschiedenen kreativen Bereichen (Holz-, Ton-, Näh-, Kreativatelier, Garten, Küche, Hauswirtschaft, Spielenachmittag, Spaziergang, Abendmahlen, Bewegung o.ä.) unterstützend tätig zu sein. Es werden mindestens 6 Wochen Einsatz gewünscht, gerne lange Einsätze, um einen tieferen Einblick in unsere Einrichtung und die Arbeit mit Menschen mit Unterstützungsbedarf zu ermöglichen.</p>
    <p>Je nach Bedarf sind auch Einsätze in unseren Wohngruppen zur Unterstützung im Tagesablauf möglich.</p>
    <p>Bei Fragen wenden Sie sich gerne an Astrid Hochbach, Gruppenleitung Atelier 5B, Zivildienstzuständige.</p>
    <p><a href="mailto:astrid.sandner@rosentau.ch">astrid.sandner@rosentau.ch</a></p>

    <h2>Projekte und Berichte</h2>
    <div class="grid">
""" + "".join(news_card(*n) for n in [
    ("Zivi Filmprojekt", ["Zivildienst", "Projekte und Arbeiten"], "16.04.2025",
     "In einer begleiteten Projektarbeit hat unser Zivi Till kleine Filme erstellt, die einen Einblick in verschiedene Bereiche des Vereins Rosentau bieten, wie z.B. das Haus Magnolia, das Atelier 5B, die…",
     "https://rosentau.ch/zivi-filmprojekt/"),
    ("Zivibericht von Noah", ["Zivildienst"], "22.01.2025",
     "Mein Einsatz im Atelier 5B war für mich eine schöne, herausfordernde, lehrreiche und berührende Erfahrung. Die Aufgaben und Möglichkeiten, sich selber einzubringen, waren vielfältig und im Team habe ich mich…",
     "https://rosentau.ch/zivibericht-von-noah/"),
    ("Insektenhotel für den Villa-Garten", ["Zivildienst", "Projekte und Arbeiten"], "08.06.2024",
     "In einem Holzbauprojekt im Rahmen seines Zivildienstes im Atelier 5B gestaltete unser Zivi Camille ein richtiges Insektenhotel-Kunstwerk. In vielen Stunden entwarf er das Modell, zeichnete Pläne und setzte sie zusammen…",
     "https://rosentau.ch/insektenhotel-fuer-den-villa-garten/"),
]) + """
    </div>
  </section>
</div>
""")

PAGES["stellen.html"] = ("Offene Stellen, Praktikum & Zivildienst", None,
    "Offene Stellen, Praktikum- und Ausbildungsangebote sowie Zivildienst im Verein Rosentau.",
    """
<div class="container">
  <header class="page-head">
    <h1>Offene Stellen</h1>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <h2>Offene Stellen</h2>
    <p>Aktuell haben wir keine offenen Stellen.</p>

    <h2>Praktikum und Ausbildung</h2>
    <p>Aktuell sind alle Positionen besetzt. Allgemeine Informationen zu Praktikum- und Ausbildungsangeboten finden Sie auf der <a href="praktikum.html">Seite «Praktikum- und Ausbildungsangebote»</a>.</p>

    <h2>Zivildienst</h2>
    <p><span class="badge badge--ok">Zivildienststelle frei</span></p>
    <p>Der Verein Rosentau bietet drei Zivildienstleistenden die Möglichkeit, bei uns ihren Einsatz abzuleisten. Alle Informationen dazu finden Sie auf der <a href="zivildienst.html">Seite «Zivildienst»</a>.</p>
  </section>
</div>
""")

PAGES["praktikum.html"] = ("Praktikum- und Ausbildungsangebote", None,
    "Praktikum- und Ausbildungsangebote im Verein Rosentau.",
    """
<div class="container">
  <header class="page-head">
    <h1>Praktikum- und Ausbildungsangebote</h1>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <p>Zur Zeit sind alle Positionen besetzt.</p>
    <p>Interessiert an einem Praktikum oder einer Ausbildung bei uns? Melden Sie sich gerne über das <a href="kontakt.html">Kontaktformular</a>.</p>
  </section>
</div>
""")

PAGES["downloads.html"] = ("Downloads", None,
    "Downloads des Verein Rosentau: Leitbild, Betriebs- und Betreuungskonzept, Jahresberichte, Produktekatalog, Flyer.",
    """
<div class="container">
  <header class="page-head">
    <h1>Downloads</h1>
  </header>
  <section class="section" style="padding-top:1rem">
    <div class="pdf-list">
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2026/05/Jahresbericht_2025_web_optimiert_compressed.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2025</strong><span>PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2026/05/Produktekatalog-2026.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Produktekatalog 2026</strong><span>Atelier 5B · PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2025/05/Betriebskonzept-Stand-05-2025.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Betriebskonzept</strong><span>Stand 05-2025 · PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2025/05/Betreuungskonzept-Stand-05-2025.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Betreuungskonzept</strong><span>Stand 05-2025 · PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2024/06/Unser-Leitbild-Stand-05-2025.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Unser Leitbild</strong><span>Stand 05-2025 · PDF</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/jahresbericht-2024/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2024</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/jahresbericht-2023/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2023</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/jahresbericht-2022/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2022</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/jahresbericht-2021/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2021</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/jahresbericht-2020/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2020</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/jahresbericht-2019/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Jahresbericht 2019</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/flyer-und-kurzbeschreibung-des-haus-magnolia/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Flyer und Kurzbeschreibung Haus Magnolia</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
      <a class="pdf-item" href="https://rosentau.ch/neuer-verein-rosentau-flyer/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Flyer «Bitte treten Sie ein» – Verein Rosentau</strong><span>Beitrag auf rosentau.ch</span></span>
      </a>
    </div>
  </section>
</div>
""")
