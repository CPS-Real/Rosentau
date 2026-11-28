# -*- coding: utf-8 -*-
"""Inhalte der Redesign-Website (1:1 übernommen von rosentau.ch)."""

STATUS_STRIP = """
<div class="status-strip" aria-label="Aktueller Platz-Status">
  <div class="status-card">
    <h3>Wohnen (31 Plätze) <span class="badge badge--warn">belegt</span></h3>
    <p>Ab 01.12. sind alle Wohnplätze an unseren Standorten belegt.</p>
  </div>
  <div class="status-card">
    <h3>Beschäftigung (26 Plätze) <span class="badge badge--warn">wenige frei</span></h3>
    <p>Momentan sind wenige Tagesstrukturplätze frei.</p>
  </div>
  <div class="status-card">
    <h3><a href="zivildienst.html">Zivildienst</a> <span class="badge badge--ok">Stelle frei</span></h3>
    <p><a href="zivildienst.html">Zivildienststelle frei</a> – wir bieten drei Zivildienstleistenden die Möglichkeit, bei uns ihren Einsatz abzuleisten.</p>
  </div>
</div>
"""

NEWS = [
    ("Fischli Aperoschalen", ["Aktuelles", "Produkte"], "02.09.2026",
     "Im Tonatelier entstehen immer neue Produkte, die wir auch saisonal anpassen. Hier passend zum Sommer diese schön gestalteten «Aperoschalen». Erhältlich bei uns im Atelier 5B an der Bahnhofstrasse 15 in…",
     "https://rosentau.ch/fischli-aperoschalen/", "img/start/news1.jpg"),
    ("Sauber Zauber – unterwegs für ein sauberes Derendingen", ["Aktuelles", "Projekte und Arbeiten"], "15.07.2026",
     "Seit Mai 2026 ist unser Projekt «Sauber Zauber» unterwegs. Mit Greifzange, Handschuhen und einer guten Portion Motivation ziehen wir zweimal pro Woche für jeweils eine Stunde durch die Strassen von…",
     "https://rosentau.ch/sauber-zauber-unterwegs-fuer-ein-sauberes-derendingen/", "img/start/news2.jpg"),
    ("Willkommen im Gartencafe 2026", ["Aktuelles", "Aus der Villa"], "20.05.2026",
     "Das Gartencafé findet 2026 zum dritten Mal im Haupthaus des Verein Rosentau statt und ist ein Ort der gelebten Inklusion. An jedem letzten Samstag der Monate Juni bis September wird…",
     "https://rosentau.ch/willkommen-im-gartencafe-2026/", "img/start/news3.jpg"),
    ("Jahresbericht 2025", ["Aktuelles", "Jahresberichte", "Downloads"], "20.05.2026",
     "Unser Jahresbericht 2025 steht als PDF zum Download bereit.",
     "https://rosentau.ch/jahresbericht-2025/", "img/start/news4.jpg"),
    ("Produktekatalog 2026", ["Aktuelles", "Aus dem Atelier", "Downloads", "Produkte"], "20.05.2026",
     "Alle Produkte des Ateliers 5B – in Kleinserien von unseren Klienten und Betreuern hergestellt – finden Sie im neuen Produktekatalog 2026.",
     "https://rosentau.ch/produktekatalog-2026/", "img/start/news5.jpg"),
    ("Elfchen-Gedichte-Spiel", ["Aktuelles", "Aus dem Atelier"], "06.05.2026",
     "Am 04.02.2026 entstanden am Krea-Nachmittag im Atelier 5B unter anderem diese Gedichte. Vorgabe war ein Begriff wie z.B. «Elefant», mit dem man dann ein «Elfchen» schreiben musste…",
     "https://rosentau.ch/elfchen-gedichte-spiel/"),
    ("Neues aus dem Näherholungsgebiet", ["Aktuelles", "Aus dem Atelier"], "06.01.2026",
     "Mit den zwei Praktikantinnen Mina und Jennifer wurde dem Textilbereich im Atelier 5B wieder Leben eingehaucht – entstanden ist ein grossartiges «NÄHERHOLUNGSGEBIET».",
     "https://rosentau.ch/neues-aus-dem-naeherholungsgebiet/"),
    ("Ausflug mit Atelier 5B zum Sikypark Cremines", ["Aktuelles", "Aus dem Atelier", "Ausflüge"], "19.11.2025",
     "Wir starten den Tag wie gewohnt im Atelier. Die Teilnehmenden sind voller Vorfreude und teilweise sichtlich aufgeregt. Wir bereiten die Sandwiches vor und sind dann startklar…",
     "https://rosentau.ch/ausflug-mit-atelier5b-zum-sikypark-cremines/"),
    ("Sommerfest 2025", ["Aktuelles", "Festivitäten"], "08.09.2025",
     "Am 31.08.2025 feierte der Verein Rosentau im Rahmen vom sommermonatlichen Gartencafé das Sommerfest in der Villa. Trotz starkem Regen war es ein rundum gelungener Anlass…",
     "https://rosentau.ch/sommerfest-2025/"),
    ("Zivi Filmprojekt", ["Aktuelles", "Aus dem Atelier", "Zivildienst"], "16.04.2025",
     "In einer begleiteten Projektarbeit hat unser Zivi Till kleine Filme erstellt, die einen Einblick in verschiedene Bereiche des Vereins Rosentau bieten, wie z.B. das Haus Magnolia, das Atelier 5B…",
     "https://rosentau.ch/zivi-filmprojekt/"),
    ("Apero zum Kauf vom blauen Haus", ["Aktuelles", "Aus dem Atelier"], "22.01.2025",
     "Am 14.1.2025 feierten wir mit einem Apéro den Kauf vom «blauen Haus» in der Bahnhofstrasse 15, Derendingen. Es war seit Langem unser Traum, das Haus, das das Atelier 5B beherbergt…",
     "https://rosentau.ch/apero-zum-kauf-vom-blauen-haus/"),
    ("Teamtag: Leitstern und Resilienz", ["Aktuelles", "Verein Rosentau"], "2024",
     "An unserem Teamtag arbeiteten wir weiter an der Erstellung unseres Leitsterns und den Leitlinien. Wo wollen wir hin in den nächsten 5 Jahren? Welche Herausforderungen kommen auf uns zu…",
     "https://rosentau.ch/aktuelles/"),
]

CATEGORIES = ["Aktuelles (23)", "Aus dem Atelier (26)", "Aus dem Haus Magnolia (3)", "Aus der Villa (11)",
              "Aus der Wohnschule Viva (2)", "Ausflüge (7)", "Downloads (8)", "Festivitäten (12)",
              "Jahresberichte (7)", "Leitbild (3)", "Neubau (2)", "Produkte (3)",
              "Projekte und Arbeiten (9)", "Verein Rosentau (11)", "Zivildienst (3)"]

TEAM_WOHN = [
    ("Barbara Hörger", "Gesamtleitung"),
    ("Valentina Ieva", "Betreuung FaBe, Berufsbildnerin FaBe"),
    ("Pascal Lelli", "Soz. Päd. HF"),
    ("Micha Pürschler", "Gruppenleitung Villa, Soz. Päd. FH"),
    ("Ilona Neumann", "Administration"),
    ("David Steiner", "Betreuung FaBe"),
    ("Eva Jackenkroll", "Köchin"),
    ("Nicole Volkmer", "Gruppenleiterin Magnolia"),
    ("Sabine Negwer", "Qualitätsverantwortliche, Springerin"),
    ("Andrea Thüler", "Gruppenleitung Viva"),
    ("Arvo Stumm", "Betreuung, Student BFF"),
    ("Alena Gugler", "Betreuung FaBe"),
    ("Ursina Fluri", "Betreuung FaBe"),
    ("Eileen Greber", "FaBe in Ausbildung"),
    ("Claudia Studer", "Soz. Päd. HF, Praxisausbildnerin"),
    ("Veronika Jackenkroll", "Hauswirtschaft"),
    ("Dominik Nussbaumer", "FaBe in Ausbildung"),
    ("Jacqueline Fiorina", "Pflegefachfrau Psychiatrie HF"),
    ("Isabel Schreiber", "Springerin, Soz. Päd. HF"),
    ("Giulia Schindler", "Aktivierungsfachfrau HF"),
    ("Katja Kleine", "Psychiatriefachfrau HF"),
    ("Friedrich Aldrup", "Technischer Dienst, Sicherheitsbeauftragter"),
    ("Brigitte Bader", "Betreuung"),
    ("Christoph Hofer", "Betreuung"),
    ("Christin Gerlach", "Sozialpädagogin"),
    ("Vanessa Bobst", "Betreuung FaGe"),
    ("Milva Enz", "Betreuung FaBe"),
]

TEAM_ATELIER = [
    ("Nicole Brechbühl", "Gruppenleitung/Betreuung, Sozialarbeiterin B.A. FHNW", "«Jedes Samenkorn schliesst in sich eine Sehnsucht ein.» Khalil Gibran"),
    ("Astrid Sandner", "Betreuung, Dipl. Kunst- und Gestaltungstherapeutin", "«Jeder ist ein Teil vom Ganzen»"),
    ("Christoph Strobel", "Betreuung, Arbeitsagoge", "«Arbeit und Tun als soziales Werkzeug. Spüren und immer wieder neu schauen wie jeder im «Biotop» seinen Platz findet»"),
    ("Ardian Gründeler", "Betreuung", "«Bei mir scheint die Sonne, auch wenn der Teller nicht leer ist.»"),
    ("Lucia Novello", "Betreuung, Dipl. med. Praxisassistentin", "«Sinnfindung indem was die Besucher tun fördern»"),
    ("Denise Magiera", "Betreuung, Sozialpädagogin HF", "«Aus meinem Herzen fliesst eine soziale und eine kreative Ader»"),
    ("Bettina Pittaro", "Betreuung, Kunsttherapeutin", "«Durch die Hände ins Tun kommen, mit dem Herzen sprechen, im Jetzt wirken.»"),
    ("Jennifer Brunner", "Betreuung, Arbeitsagogin i.A.", "«Kleine Schritte, sind besser als keine Schritte.»"),
    ("Nino Jackenkroll", "Betreuung", "«Lass mal zusammen sein, wer wir sind.»"),
]


def news_card(title, cats, date, excerpt, url, img=None):
    chips = "".join(f'<span class="chip">{c}</span>' for c in cats)
    media = f'<div class="card-media"><img src="{img}" alt="" loading="lazy"></div>' if img else ""
    return f"""
<article class="card news-card">
  {media}
  <div class="card-meta"><time>{date}</time><span class="chips">{chips}</span></div>
  <h3>{title}</h3>
  <p>{excerpt}</p>
  <a class="card-link" href="{url}">weiterlesen</a>
</article>"""


def house_cards():
    return """
<div class="grid grid-3">
  <article class="card">
    <div class="card-media"><img src="img/villa/header.jpg" alt="Wohnheim Villa Rosentau" loading="lazy"></div>
    <h3>Wohnheim Villa Rosentau</h3>
    <p>Gründungs- und Haupthaus im Ortszentrum von Derendingen – Alt- und Neubau mit grossem, naturnahem Garten. 20 Zimmer, davon 12 moderne Neubauzimmer mit Lavabo, rollstuhlgängig dank Lift.</p>
    <p>Hauptstrasse 32, CH-4552 Derendingen</p>
    <a class="card-link" href="wohnheim-villa.html">Mehr zur Villa</a>
  </article>
  <article class="card">
    <div class="card-media"><img src="img/magnolia/header.jpg" alt="Haus Magnolia" loading="lazy"></div>
    <h3>Haus Magnolia</h3>
    <p>Sozialtherapeutisches Wohnsetting für bis zu 7 Bewohner*innen in ruhiger, naturnaher Umgebung in Balsthal – mit Schwerpunkt auf Neurodivergenz (ASS/AD(H)S) und psychischen Beeinträchtigungen.</p>
    <p>Gerstenackerweg 6, 4710 Balsthal</p>
    <a class="card-link" href="haus-magnolia.html">Mehr zum Magnolia</a>
  </article>
  <article class="card">
    <div class="card-media"><img src="img/viva/header.jpg" alt="Aussenwohngruppe Viva" loading="lazy"></div>
    <h3>Aussenwohngruppe Viva</h3>
    <p>Wohnschule für 6 Personen im «blauen Haus» an der Bahnhofstrasse 15 in Derendingen – für Menschen, die möglichst selbständig leben wollen und gleichzeitig gemeinschaftliches Leben schätzen.</p>
    <p>Bahnhofstrasse 15, 4552 Derendingen</p>
    <a class="card-link" href="aussenwohngruppe-viva.html">Mehr zum Viva</a>
  </article>
</div>
"""


def person_card(name, role, motto=None):
    motto_html = f'<p class="motto">{motto}</p>' if motto else ""
    return f"""
<article class="card person-card">
  <h3>{name}</h3>
  <p class="role">{role}</p>
  {motto_html}
</article>"""
