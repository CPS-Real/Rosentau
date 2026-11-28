# -*- coding: utf-8 -*-
"""Seiteninhalte Teil A: Start, Wohnen, Häuser, Atelier 5B."""
from content import STATUS_STRIP, NEWS, news_card, house_cards

PAGES = {}

PAGES["index.html"] = ("Start", "home",
    "Sozialtherapeutische Wohngemeinschaften und Tagesstätte in Derendingen und Balsthal (Kanton Solothurn).",
    """
<section class="hero">
  <div class="container">
    <span class="eyebrow">Verein Rosentau · Derendingen &amp; Balsthal</span>
    <h1>Willkommen im Rosentau!</h1>
    <p class="lead">In einem Kreis von Mitmenschen verankert zu sein und einer sinnvollen Aufgabe nachzugehen, sind Grundbedürfnisse unserer menschlichen Natur.</p>
    <p class="lead">Der Verein Rosentau bietet ein Zuhause für erwachsene Menschen, die auf Begleitung in der Gestaltung ihres Lebens angewiesen sind. Wir schaffen einen Ort, an dem persönliche Lebensentwürfe ungeachtet von Herkunft, Religion, Geschlecht und Alter Platz haben.</p>
    <blockquote class="quote">
      <p>«Gast sein ist gut, heimkommen ist besser.»</p>
      <cite>aus Gabun</cite>
    </blockquote>
    <div class="btn-row">
      <a class="btn btn--primary" href="spenden.html">Jetzt spenden</a>
      <a class="btn btn--ghost" href="wohnen.html">Unsere Häuser entdecken</a>
    </div>
    <div class="hero-band"><img src="img/start/header.jpg" alt="Villa Rosentau in Derendingen – Aussenansicht mit Garten"></div>
  </div>
</section>

<section class="section" aria-labelledby="aktuelles">
  <div class="container">
    <div class="section-title">
      <h2 id="aktuelles">Aktuelles</h2>
      <a class="more" href="aktuelles.html">Mehr Aktuelles …</a>
    </div>
    <div class="grid">
""" + "".join(news_card(*n) for n in NEWS[:5]) + """
    </div>
  </div>
</section>

<section class="section" aria-label="Platz-Status" style="padding-top:0">
  <div class="container">
""" + STATUS_STRIP + """
  </div>
</section>

<section class="section" aria-labelledby="angebote" style="padding-top:0">
  <div class="container">
    <div class="section-title"><h2 id="angebote">Unsere Angebote</h2></div>
""" + house_cards() + """
    <article class="card card--feature" style="margin-top:1.2rem">
      <h3>Tagesstätte Atelier 5B</h3>
      <p>Tagesstruktur mit vielfältigen kreativen Angeboten unter dem Motto «zäme schaffe, zäme sii» – in der Holzwerkstatt, im Ton- und Kreativatelier, in Küche, Garten und Musikraum.</p>
      <a class="card-link" href="atelier-5b.html">Mehr zum Atelier 5B</a>
    </article>
  </div>
</section>

<section class="section" aria-labelledby="spenden" style="padding-top:0">
  <div class="container">
    <div class="card card--feature" style="max-width:60rem">
      <h2 id="spenden" style="color:#fff">Spenden</h2>
      <p>Wir freuen uns über eine direkte Spende auf das Konto unter der IBAN <strong>CH55 0079 0016 2471 0232 5</strong> mit dem Stichwort «Spende» – oder nutzen Sie den TWINT-Button.</p>
      <div class="btn-row">
        <a class="btn btn--light" href="spenden.html">Spenden</a>
        <a class="btn btn--light" href="https://donate.raisenow.io/kpvtd">TWINT Spende</a>
      </div>
    </div>
  </div>
</section>
""")

PAGES["wohnen.html"] = ("Wohnen", "wohnen",
    "Wohnen im Verein Rosentau: Wohnheim Villa, Haus Magnolia und Aussenwohngruppe Viva – 31 Plätze.",
    """
<div class="container">
  <header class="page-head">
    <h1>Wohnen</h1>
    <p class="lead">Der Verein Rosentau bietet erwachsenen Menschen, die auf Begleitung in der Gestaltung ihres Lebens angewiesen sind, ein Zuhause an drei Standorten in Derendingen und Balsthal.</p>
  </header>
  <section class="section">
""" + STATUS_STRIP + """
  </section>
  <section class="section" style="padding-top:0">
""" + house_cards() + """
  </section>
</div>
""")

PAGES["wohnheim-villa.html"] = ("Wohnheim Villa Rosentau", "wohnen",
    "Wohnheim Villa Rosentau – Gründungs- und Haupthaus in Derendingen mit grossem Garten.",
    """
<div class="container">
  <header class="page-head">
    <div class="page-band"><img src="img/villa/header.jpg" alt="Wohnheim Villa Rosentau"></div>
    <h1>Wohnheim Villa Rosentau</h1>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <h2>Über das Haus</h2>
    <p>Das Gründungs- und zugleich Haupthaus unserer Institution Verein Rosentau steht im Ortszentrum von Derendingen bei Solothurn. Auf Ende 2018 wurde das Haus durch einen Neubau ergänzt. Der grosse Garten wurde gut zugänglich gestaltet. Er ist westwärts von einem natürlichen Bachlauf umgeben. Verschiedene Plätze laden zum Verweilen, Spielen oder Grillen ein.</p>
    <p>Die beiden Häuser sind als ein Ganzes geführt und betreut.</p>
    <p>Die acht Villazimmer sind renoviert. Im Neubau gibt es zwölf moderne Zimmer mit Lavabo. Der Lift macht sie rollstuhlgängig.</p>
    <p>Die Zimmer sind alle mit Holzböden/Parket ausgestaltet. Auf jeder Etage gibt es Sanitärräume. Für die Bewohner*innen stehen weitere, teils grosszügige Räume zur Nutzung: Essen und Gemeinschaft, Ausruhen und sein, Kreativität, Fernsehen, Besucher, Hauswirtschaft und Waschen.</p>
    <p>Dem Team stehen ein grosses Büro, ein Sitzungsraum und ein Pikettzimmer als Rückzugsort zur Verfügung.</p>
    <p>Für die Velos gibt es einen grossen hölzernen Unterstand. Für die Autos gibt es begrenzte Parkplätze im Angebot.</p>

    <h2>Über das Team</h2>
    <p>Lebendig, von jung bis alt. Gut ein Dutzend Mitarbeiter*innen aus Pflege, Sozialpädagogik, Betreuung, Administration, Hauswartung, Reinigung, Küche, Studierende und Lernende.</p>
    <p>Wir sind multidisziplinär mit externen Fachpersonen und Ämtern, intern mit unseren ergänzenden Angeboten vernetzt. Das Betreuungskonzept leitet uns.</p>

    <h2>Kontakt</h2>
    <div class="card address-card">
      <address>
        <strong>Verein Rosentau – Wohnheim Villa Rosentau</strong><br>
        Hauptstrasse 32<br>
        CH-4552 Derendingen<br><br>
        Telefon <a href="tel:+41326826843">032 682 68 43</a><br>
        Fax 032 530 03 24<br>
        <a href="mailto:info@rosentau.ch">info@rosentau.ch</a>
      </address>
    </div>

    <h2>Galerie</h2>
    <div class="gallery-grid">
""" + "".join(f'      <figure class="gallery-item"><img src="img/villa/{i:02d}.jpg" alt="Wohnheim Villa – Impression {i}" loading="lazy"></figure>\n' for i in range(1, 11)) + """    </div>
  </section>
</div>
""")

PAGES["haus-magnolia.html"] = ("Haus Magnolia", "wohnen",
    "Haus Magnolia in Balsthal – sozialtherapeutisches Wohnsetting für bis zu 7 Bewohner*innen.",
    """
<div class="container">
  <header class="page-head">
    <div class="page-band"><img src="img/magnolia/header.jpg" alt="Haus Magnolia in Balsthal"></div>
    <h1>Magnolia</h1>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <h2>Magnolia</h2>
    <p>Das Magnolia ist ein sozialtherapeutisches Wohnsetting für Erwachsene mit psychischen Beeinträchtigungen, IV-relevanten besonderen Wahrnehmungs- und Verarbeitungsweisen (ASS und AD(H)S) oder in herausfordernden Lebenssituationen. In einer ruhigen und naturnahen Umgebung bietet das Magnolia einen geschützten Lebensraum, in dem Menschen ankommen, zur Ruhe kommen und neue Perspektiven entwickeln können.</p>
    <p>Als Wohngemeinschaft mit überschaubarem, familiärem Ambiente bietet das Magnolia Platz für bis zu 7 Bewohner*innen. Das Zusammenleben ist geprägt von Wertschätzung, Verlässlichkeit und einem respektvollen Miteinander. Das Magnolia versteht sich als Ort, an dem Menschen Stabilität, Zugehörigkeit und individuelle Entwicklungsmöglichkeiten finden. Für manche Bewohner*innen steht die persönliche Weiterentwicklung und die Vorbereitung auf ein selbständigeres Leben im Vordergrund, für andere ist das Magnolia längerfristig ein Zuhause, das Sicherheit, Orientierung und Unterstützung bietet. Die Bewohner*innen sind täglich bis in die Abendstunden betreut. Spätabends und in der Nacht findet die Betreuung durch ein Pikettdienst vor Ort statt.</p>

    <h2>Zielgruppe</h2>
    <p>Das Angebot richtet sich an Erwachsene, die freiwillig in das Wohnsetting eintreten und bereit sind, sich auf gemeinschaftliches Wohnen und persönliche Entwicklungsprozesse einzulassen.</p>
    <p>Ein besonderer Schwerpunkt liegt auf der Begleitung von Menschen mit einer IV-relevanten Neurodivergenz (aus dem Autismus-Spektrum, mit ADHS oder vergleichbaren Wahrnehmungs- und Verarbeitungsbesonderheiten). Ebenso richtet sich das Angebot an Menschen mit psychischen Beeinträchtigungen, die vorübergehend oder längerfristig Unterstützung bei der Gestaltung und Bewältigung ihres Lebensalltags benötigen.</p>
    <p>Die Aufnahme erfolgt individuell und orientiert sich an den persönlichen Bedürfnissen, Entwicklungsmöglichkeiten und Ressourcen der Interessent*innen.</p>

    <h2>Ziele</h2>
    <p>Ziel des Magnolia ist es, Menschen dabei zu unterstützen, ein möglichst selbstbestimmtes und ihren individuellen Möglichkeiten entsprechendes Leben zu gestalten.</p>
    <p>Im Mittelpunkt stehen die Stabilisierung der Lebenssituation, die Förderung von Selbstwirksamkeit und Selbstständigkeit sowie die Stärkung persönlicher Ressourcen. Ebenso wichtig sind das Erleben von Zugehörigkeit, die Verbesserung der Lebensqualität und die Förderung gesellschaftlicher Teilhabe.</p>
    <p>Das Magnolia bietet Raum, um eigene Bedürfnisse besser wahrzunehmen, individuelle Regulationsstrategien zu entwickeln und Sicherheit im Umgang mit den Anforderungen des Alltags zu gewinnen. Entwicklung verstehen wir als einen individuellen Prozess, der sowohl Veränderung und Wachstum als auch Ankommen, Wohlbefinden und das Finden eines passenden Lebensortes und einer entsprechenden Beschäftigung umfassen kann.</p>

    <h2>Leben und Begleitung im Magnolia</h2>
    <p>Unsere Arbeit basiert auf einer ressourcenorientierten, wertschätzenden und personenzentrierten Haltung. Wir begegnen den Bewohner*innen auf Augenhöhe und gestalten gemeinsam einen Alltag, der Sicherheit, Orientierung und individuelle Entwicklung ermöglicht.</p>
    <p>Wohngemeinschaftliche Strukturen, klare Absprachen, Verlässlichkeit und ein möglichst druckarmes Umfeld bilden die Grundlage unseres Zusammenlebens. Gemeinsam mit den Bewohner*innen entwickeln wir individuelle Tagesstrukturen und unterstützen sie dabei, ihre Fähigkeiten zu stärken, Verantwortung zu übernehmen und ihren Alltag entsprechend ihren Möglichkeiten und Bedürfnissen zu gestalten.</p>
    <p>Ein wichtiger Bestandteil unserer Begleitung ist die Förderung von Selbstregulation, sozialem Lernen und einem achtsamen Umgang mit den eigenen Bedürfnissen und Grenzen. Dabei orientieren wir uns an den individuellen Voraussetzungen und Entwicklungsschritten der Bewohner*innen.</p>
    <p>Kreative, praktische und gemeinschaftliche Tätigkeiten sowie die naturnahe Umgebung eröffnen vielfältige Erfahrungs- und Entwicklungsräume. Eine ausgewogene Tagesstruktur, sinnstiftende Beschäftigungen und soziale Teilhabe unterstützen die Bewohner*innen dabei, Stabilität zu gewinnen und ihre persönlichen Potenziale zu entfalten.</p>
    <p>Die Zusammenarbeit mit Angehörigen, gesetzlichen Vertretungen, Fachpersonen und weiteren beteiligten Stellen verstehen wir als wichtigen Bestandteil einer ganzheitlichen Begleitung.</p>

    <h2>Flyer</h2>
    <div class="pdf-list">
      <a class="pdf-item" href="https://rosentau.ch/flyer-und-kurzbeschreibung-des-haus-magnolia/">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Flyer und Kurzbeschreibung des Haus Magnolia</strong><span>auf rosentau.ch ansehen</span></span>
      </a>
    </div>

    <h2>Kontakt</h2>
    <div class="card address-card">
      <address>
        <strong>Verein Rosentau – Haus Magnolia</strong><br>
        Gerstenackerweg 6<br>
        4710 Balsthal<br><br>
        Telefon <a href="tel:+41625446444">062 544 64 44</a><br>
        <a href="mailto:info@hausmagnolia.ch">info@hausmagnolia.ch</a>
      </address>
    </div>

    <h2>Galerie</h2>
    <div class="gallery-grid">
""" + "".join(f'      <figure class="gallery-item"><img src="img/magnolia/{i:02d}.jpg" alt="Haus Magnolia – Impression {i}" loading="lazy"></figure>\n' for i in range(1, 22)) + """    </div>
  </section>
</div>
""")

PAGES["aussenwohngruppe-viva.html"] = ("Aussenwohngruppe Viva", "wohnen",
    "Aussenwohngruppe Viva / Wohnschule – Bahnhofstrasse 15, Derendingen. Platz für 6 Personen.",
    """
<div class="container">
  <header class="page-head">
    <div class="page-band"><img src="img/viva/header.jpg" alt="Aussenwohngruppe Viva"></div>
    <h1>Aussenwohngruppe Viva</h1>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <p><strong>Die Aussenwohngruppe Viva versteht sich als Wohnschule und steht erwachsenen Personen offen, die über die grundlegenden Fähigkeiten für selbständiges Wohnen verfügen, jedoch in verschiedenen Bereichen des täglichen Lebens Unterstützung suchen und ihre Kompetenzen ausbauen möchten.</strong></p>
    <p>Insbesondere richtet sich das Angebot an Menschen, die eine IV-Leistung oder Sozialhilfe beziehen.</p>
    <p>Das Leben im Viva bietet Möglichkeiten, um sich Orte der Entfaltung und Geborgenheit zu schaffen und gibt Impulse für die persönliche Entwicklung.</p>
    <p>Empathie, Gleichwertigkeit, Verantwortung und Vertrauen bilden den Nährboden für Mut und Entwicklungsfreude, um Neues auszuprobieren und zu wachsen.</p>
    <p>Ziel ist, anstehende alltagspraktische Aufgaben wahrzunehmen, mit Zuversicht durch den Tag zu gehen und allmählich zu lernen, die Verantwortung für sich selbst wieder zu übernehmen. Besonders liegt dem Team am Herzen, dass schlummernde Kräfte wiederentdeckt werden und persönliche Lebensträume Raum bekommen.</p>
    <p>Durch das Zusammenleben mit anderen besteht die Möglichkeit zur Geselligkeit und Begegnung. Das Haus bietet genauso Raum für Rückzug und Schutz.</p>
    <p>Das Besondere an diesem Angebot sind der grosse Garten, eine Gemeinschaftsküche sowie ein Gemeinschaftswohnraum mit gemütlicher Sitzecke und Balkon. Deshalb richtet sich dieses Angebot insbesondere an Menschen, die so weit wie möglich selbständig leben wollen und gleichzeitig an gemeinschaftlichem Leben interessiert sind.</p>
    <p>Haustiere können je nach Gruppenzusammensetzung und in Absprache möglich.</p>

    <h2>Über das Haus</h2>
    <p>Das «Viva» bietet Platz für 6 Personen. Alle Einzelzimmer stehen mit einer Grundausstattung zur Verfügung. Die Wohnung befindet sich im blauen Haus direkt oberhalb unseres Ateliers 5B.</p>

    <h2>Kontakt</h2>
    <div class="card address-card">
      <address>
        <strong>Verein Rosentau – Aussenwohngruppe Viva</strong><br>
        Bahnhofstrasse 15<br>
        4552 Derendingen<br><br>
        Telefon <a href="tel:+41326810389">032 681 03 89</a><br>
        <a href="mailto:viva@rosentau.ch">viva@rosentau.ch</a>
      </address>
    </div>

    <h2>Galerie</h2>
    <div class="gallery-grid">
""" + "".join(f'      <figure class="gallery-item"><img src="img/viva/{i:02d}.jpg" alt="Aussenwohngruppe Viva – Impression {i}" loading="lazy"></figure>\n' for i in range(1, 5)) + """    </div>
  </section>
</div>
""")

PAGES["atelier-5b.html"] = ("Tagesstätte Atelier 5B", "atelier",
    "Tagesstätte Atelier 5B in Derendingen – Tagesstruktur mit kreativen und handwerklichen Angeboten. 26 Plätze.",
    """
<div class="container">
  <header class="page-head">
    <h1>Tagesstätte Atelier 5B</h1>
    <p class="lead">Beschäftigung (26 Plätze): Momentan sind wenige Tagesstrukturplätze frei.</p>
  </header>
  <section class="section prose" style="padding-top:1rem">
    <h2>Willkommen im Atelier 5B</h2>
    <p>Der Verein Rosentau bietet den Teilnehmenden des Ateliers 5B eine Tagesstruktur mit einem vielfältigen Angebot. Unter dem Motto «zäme schaffe, zäme sii» orientieren wir uns an den Bedürfnissen und Möglichkeiten der teilnehmenden Menschen und ermöglichen Einbindung, Selbstbestimmung, Kreativität und Entwicklung. Programm und Pensum werden individuell festgelegt.</p>
    <p>Das Atelier 5B zeichnet sich als ein Ort mit künstlerischen und handwerklichen Projekten, Bildungsprogrammen aus. Wir bieten soziale Kontakte, unterstützende Gespräche und last but not least kulinarische Genüsse an. Pausenverpflegung steht bereit und täglich wird ein Mittagessen zubereitet.</p>

    <h2>Unsere fünf B</h2>
    <div class="def-list">
      <div class="def-card"><h3>(B)egegnung</h3><p>Das Atelier ist in erster Linie ein Ort der Begegnung. Ein Ort, an dem man gerne andere Menschen trifft, zusammenarbeitet und etwas unternimmt.</p></div>
      <div class="def-card"><h3>(B)eschäftigung</h3><p>In der Holzwerkstatt, im Ton- und im Kreativatelier, in der Küche, im Garten und im Musikraum stehen Materialien zur Verfügung, mit denen wir zusammen Ideen aller Art verwirklichen.</p></div>
      <div class="def-card"><h3>(B)ildung</h3><p>Es besteht die Möglichkeit, bestehendes Wissen zu erweitern und neue Kompetenzen in folgenden Gebieten zu erlernen: Selbstkompetenz, Sozialkompetenz, Sprache, Computer/Handy, Bewerbungsdossier.</p></div>
      <div class="def-card"><h3>(B)ziehung</h3><p>Das Team steht mit den Atelier Teilnehmenden in lebendiger Beziehung. Gemeinsam wird untersucht und gespürt, was dem Einzelnen in seiner jeweiligen Situation guttut und wo jemand Unterstützung braucht.</p></div>
      <div class="def-card"><h3>(B)eratung</h3><p>Wir arbeiten im Bezugspersonensystem. Hier werden aktuelle Themen gemeinsam erkundet, Ziele vereinbart und daraus resultierende Schritte geplant und begleitet.</p></div>
    </div>

    <h2>Produkte</h2>
    <p>Wir freuen uns sehr wenn sie an unseren Produkten Interesse haben! Alle Produkte werden von unseren Klienten und Betreuern in Kleinserien hergestellt!</p>
    <p>Gerne nehmen wir auch Bestellungen entgegen! Schreiben Sie uns eine eMail oder rufen uns Werktags zwischen 8–16 Uhr an.</p>
    <p><strong>Tipp: Sie finden einen Teil unserer Produkte auch im HeimArt Laden in Solothurn.</strong></p>
    <p><a href="https://heimart.ch"><img class="inline-logo" src="img/heimart.png" alt="HeimArt Laden Solothurn"></a></p>
    <p><strong>Bitte beachten Sie, dass die einzelnen Produkte immer etwas in Qualität und Ausführungen variieren, ebenso bitten wir um genügend Vorlaufzeit für Bestellungen.</strong></p>
    <p>Hier kann der Produktekatalog herunter geladen werden:</p>
    <div class="pdf-list">
      <a class="pdf-item" href="https://rosentau.ch/wp-content/uploads/2026/05/Produktekatalog-2026.pdf">
        <span class="doc-icon" aria-hidden="true">📄</span>
        <span><strong>Produktekatalog 2026</strong><span>PDF herunterladen</span></span>
      </a>
    </div>

    <h2>Kontakt</h2>
    <div class="card address-card">
      <address>
        <strong>Verein Rosentau – Atelier 5B</strong><br>
        Bahnhofstrasse 15<br>
        4552 Derendingen<br><br>
        Telefon <a href="tel:+41325303916">032 530 39 16</a><br>
        <a href="mailto:atelier@rosentau.ch">atelier@rosentau.ch</a>
      </address>
    </div>

    <h2>Aus dem Atelier</h2>
    <div class="grid">
""" + "".join(news_card(*n) for n in NEWS[:6]) + """
    </div>
    <p style="margin-top:1.2rem"><a href="aktuelles.html">Mehr Aktuelles …</a></p>
  </section>
</div>
""")
