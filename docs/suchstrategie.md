# Suchstrategie

Ziel sind Meldungen über die Einführung, den bestehenden Pflichtunterricht, seine Ausgestaltung oder die politische Debatte um Informatik als Pflichtfach an Schulen. Forderungen, Ablehnung und Verzögerungen gehören dazu. Allgemeine Digitalisierung, Medienkompetenz, Programmierkurse und Wahlpflichtangebote allein genügen nicht.

## Suche und Aufnahme getrennt prüfen

Google News wird mit mehreren einzelnen Abfragen durchsucht. Der bisherige Suchbegriff „Pflichtfach Informatik“ bleibt einschließlich Länder- und Quellensuchen erhalten. Hinzu kommen „Informatik als Pflichtfach“, „Informatik wird Pflichtfach“, „Informatik soll“ zusammen mit „Pflichtfach“, „Informatik“ zusammen mit „zum Pflichtfach“, „Informatik-Pflichtfach“ sowie verpflichtender, obligatorischer und verbindlicher Informatikunterricht. RSS/Atom und die öffentliche WordPress-Artikelschnittstelle ergänzen die Suche.

Ein Treffer einer breiteren Suchabfrage ist noch kein Aufnahmebeleg. Titel, gelieferter Teaser oder über die Artikelschnittstelle gelieferter Volltext müssen eine unterstützte Formulierung enthalten. Felder und Sätze werden nicht zusammengesetzt. Bei der bisher verwendeten exakten Google-Abfrage bleibt der Indexnachweis zulässig, auch wenn der Suchbegriff im knappen Anreißer fehlt.

Die Variantenprüfung erlaubt zwischen „Informatik“ und „Pflichtfach“ nur eine begrenzte Liste von Verben und Funktionswörtern, beispielsweise „soll künftig zum“. Damit reicht „Informatik wird ausgebaut, während Wirtschaft Pflichtfach wird“ nicht aus. „Wahlpflichtfach“ ist kein „Pflichtfach“. Hochschul- und Studienkontexte im selben Satz werden bei den neuen Varianten ausgeschlossen. Ein negativer oder fragender Satz über das Pflichtfach ist dagegen inhaltlich relevant und wird nicht pauschal ausgeschlossen.

## Originalteaser

RSS-Beschreibungen und Atom-Summaries werden als Quellentexte gespeichert. Google-News-Beschreibungen werden nicht als Teaser ausgegeben, da sie häufig nur Titel und Quelle wiederholen. Beim Originalabruf werden Open-Graph-, normale Description- und Twitter-Description-Metadaten in dieser Reihenfolge geprüft. Der Seitentitel muss zum gespeicherten Beitrag passen, damit beispielsweise eine Weiterleitung zur Startseite keinen allgemeinen Portaltext liefert. Es werden keine ersten Absätze automatisch abgeschnitten und keine Ersatztexte erzeugt.

Ohne Originalteaser erscheint nur der Titel mit Quelle. Die regionale Modellprüfung bleibt davon getrennt. Die Herkunft steht im Datenfeld `summary_source`; alte Vorschautexte ohne Herkunftsnachweis werden entfernt.

## Grenzen und Weiterentwicklung

Die Regeln bevorzugen eindeutige Treffer. Formulierungen mit längeren Einschüben oder einem Fachbezug erst im Folgesatz können weiterhin fehlen. Ebenso begrenzen Suchindex, Feed-Zeitraum, nicht erreichbare Seiten und Bezahlschranken die Abdeckung. Die Sammlung ist kein vollständiges Pressearchiv.

Neue Formulierungen werden anhand konkreter fehlender Beiträge ergänzt und jeweils mit passenden sowie irreführenden Beispielen getestet. Eine breite Suche nur nach „Informatik“ wird nicht ungeprüft übernommen. Auch eine Modellentscheidung ersetzt keinen überprüfbaren Bezug zur Pflichtfachdebatte. Neue Daten werden weiterhin als PR zur Durchsicht vorgeschlagen.

Beispiele für unterschiedliche Ausdrucksweisen finden sich bei der [KMK](https://www.kmk.org/staendige-wissenschaftliche-kommission-der-kultusministerkonferenz-swk/presse.html) („Informatik als Pflichtfach“) und im [Bildungsportal Niedersachsen](https://bildungsportal-niedersachsen.de/allgemeinbildung/unterrichtsfaecher/mathematische-und-technische-faecher/informatik/unterstuetzungsangebote) („Informatik-Pflichtfach“).

## Personennamen bei der Länderzuordnung

Explizite Nennungen von Julia Willie Hamburg, Julia Hamburg oder Ministerin Hamburg zählen nicht als Hinweis auf das Bundesland Hamburg. Andere Ortsnennungen desselben Beitrags bleiben auswertbar; der Name allein führt auch nicht automatisch zu Niedersachsen. Diese Unterscheidung gilt für die regelbasierte Zuordnung und den Auftrag an die Volltextprüfung. Zwei entsprechende Fehlzuordnungen im vorhandenen Bestand sind über die Zuordnungsdatei auf Niedersachsen korrigiert.

Für jede allgemeine Google-News-Abfrage gibt es zusätzlich einen Durchlauf für die letzten 30 Tage. Das überlappende Zeitfenster ergänzt die Archivsuche. Die Aufnahmebedingungen bleiben gleich. Beim Abgleich der Wochenstände werden identische Artikel-IDs und bereits vorhandene Zieladressen übersprungen.

## Bestätigte Ausschlüsse

In `data/exclusions.json` stehen bestätigte Fälle nach Artikel-ID mit Titel, Quelle, Zieladresse, Issue-Nummer und Grund. Die Gründe sind fehlender Themenbezug (`unrelated`), anderes Fach oder Wahlpflichtangebot (`other_subject`) und keine Nachricht (`not_news`). Der Workflow übernimmt die Artikelangaben aus dem Bestand. Das Issue darf nur die ID, die bisherigen Regionen, die Formatversion und einen vorgegebenen Grund enthalten.

Die Rohdaten bleiben für die Auswertung erhalten. Beim statischen Build werden Treffer mit derselben ID oder identischer URL ausgefiltert. Für eine Rücknahme den Eintrag per PR entfernen. Wiederkehrende Fehlertypen können anhand der Liste manuell geprüft und als Suchregeln mit Gegenbeispielen ergänzt werden. Ein einzelner Ausschluss sperrt keine ganze Quelle und keine Schlagwörter. Bei passenden Beiträgen mit falschem Bundesland, etwa wegen eines Personennamens, genügt eine regionale Korrektur.
