"""NAZA – Reiter „Interviews“: der Verlauf des Films, Gespräch für Gespräch, in Filmreihenfolge.
Alles in eigenen Worten und indirekter Rede nach den deutschen Untertiteln (Transkript vom 08.12.2026, liegt nicht im Repo).
Jeder Eintrag: (Titel, von, bis, Thema, Liste, Schlüssel des Diagramms oder None). Zeiten h:mm, auf die Minute abgerundet;
„bis“ ist der Beginn des nächsten Abschnitts. Die Nummern zählen Abschnitte des Films, nicht Personen."""
AG = "{{a:dokus-nazaabgleich|Abgleich}}"
F = "**Frage:** "; AW = " – **Antwort:** "

AB = [
("🎬 Vorspann: Warnung und Schutz der Befragten", "0:00", "0:01", "r", [
 "Der Film beginnt mit einem Warnhinweis: Es folgen drastische Schilderungen und Bilder.",
 "Eine Tafel erklärt: Die Befragten sagen unter der Bedingung aus, anonym zu bleiben. Aussehen und Stimme sind digital verändert.",
 "Erste Archivbilder: Israelisches Nachrichtendienstkorps, Tel Aviv, 1970er-Jahre – ein Ausbilder kündigt Unterricht in arabischen Verben an.",
 "📚 [Ergänzung] Das Transkript nennt keine Sprecher. Die Nummern der Gespräche zählen deshalb Abschnitte des Films, nicht Personen: Wo am Inhalt ein Wechsel erkennbar ist, beginnt ein neuer Abschnitt. „Er“ steht für „der Befragte“ – über das Geschlecht sagt das nichts.",
 "❓ Wer die Befragten sind, lässt sich von außen nicht nachprüfen – siehe " + AG + "."], None),

("🎙 1 · Ausbildung: Luftangriffe planen", "0:01", "0:02", "begriff", [
 "Gespräch 1 – jemand aus der Planung von Luftangriffen; gesprochen wird nachts auf einem Dach in Tel Aviv.",
 "Einstieg: Das Ausbildungsprogramm sei hoch angesehen; dort lerne man, Luftangriffe zu planen. In einem System seien alle Ziele der Luftwaffe erfasst.",
 F + "Arbeitest du am Rechner?" + AW + "Ja.",
 F + "Hast du in Gaza die Zerstörung von Gebäuden geplant?" + AW + "Ja, daran habe er eindeutig mitgewirkt.",
 F + "Weißt du noch, wie viele?" + AW + "Nein.",
 "Zum Ort des Gesprächs: Das Thema sei für ihn sehr heikel. Gebe er seine Identität preis, komme er für diese Enthüllungen in Israel ins Gefängnis. Auf dem Dach störe niemand – man sehe die Stadt, werde aber selbst nicht gesehen.",
 "❓ Ob der Satz zum Gefängnis von derselben Person stammt, ist im Transkript nicht erkennbar.",
 "🔗 Wie die Regierung auf die Aussagen reagierte: " + AG + ", Prüfstand."], None),

("🎙 2 · Am Bildschirm: Was „NAZA“ bedeutet", "0:02", "0:05", "begriff", [
 "Gespräch 2 – der Befragte zeigt, wie er am Bildschirm ein Gebäude für einen Angriff vorbereitet, und erklärt den Begriff.",
 "Ablauf laut ihm: Auf dem Bild liegen mehrere Gebäude, eines davon ist das Ziel. Zuerst misst er die Grundfläche (im Beispiel 20 mal 15 Meter), dann bestimmt er die Zahl der Stockwerke – an den Fenstern oder über die Höhe; ein Stockwerk in Gaza sei etwa drei Meter hoch.",
 "Beispiel: Im sechsten Stock halte sich ein Hamas-Kämpfer auf, nach Einschätzung des Nachrichtendienstes aber auch vier Zivilisten. Die „NAZA“ dieser Etage betrage also vier.",
 F + "Was ist NAZA?" + AW + "Der Kollateralschaden – die Zahl der zivilen Opfer eines Angriffs.",
 "📌 Man sage „15 NAZA“ – nicht, dass 15 Menschen sterben werden, und erst recht nicht, dass es Frauen und Kinder sind.",
 F + "Kanntest du die NAZA-Zahlen?" + AW + "Er erinnere sich nicht. " + F + "Kennst du jemanden, der sie kennt und mit mir reden würde?" + AW + "Ja, aber der wolle sich wohl nicht äußern.",
 "Das Gespräch wird von einem Raketenalarm unterbrochen; jemand fragt nach einem Schutzraum. Die Raketen kämen aus Gaza.",
 "📚 [Ergänzung] Das Völkerrecht nennt keine feste Zahl: Verboten ist ein Angriff, wenn die erwarteten zivilen Verluste außer Verhältnis zum erwarteten militärischen Vorteil stehen – abgewogen wird im Einzelfall (Quelle im " + AG + ")."], None),

("🎙 3 · Zwei Himmel, 24 Befragte, lückenlose Überwachung", "0:05", "0:06", "vor", [
 "Gespräch 3 – ein Angehöriger des Nachrichtendienstkorps über die Überwachung; davor ein Bild und eine Tafel.",
 "Bild: der Himmel über Gaza und der Himmel über Tel Aviv. Dazu der Gedanke: Wer im Nachrichtendienst arbeitet, erkenne zwei Wirklichkeiten zugleich – eine sichtbare und eine unsichtbare.",
 "Tafel: Der Film enthält Interviews mit 24 israelischen Nachrichtendienstoffizieren und Soldaten, die Palästinenser in Gaza überwacht und aus der Ferne getötet haben.",
 "Aussage: In der Ausbildung habe es geheißen, alle Palästinenser wüssten, dass sie ständig überwacht werden – jedes Telefonat, jede Textnachricht, der Standort jedes Telefons.",
 "Der Befragte sagt, er sei dafür verantwortlich, wie Informationen gesammelt werden; die technischen Mittel dafür habe man.",
 "📌 Wer mithört, fühle sich „ein bisschen wie Gott“.",
 "🔗 " + AG + ": Überwachung – Brief von 43 Reservisten (2014)."], None),

("🎞 Rückblende: Gaza in den 1970er-Jahren", "0:06", "0:07", "vor", [
 "Einschub – Archivbilder aus Gaza: Eine neue Telefonzentrale wird eröffnet; ein Redner dankt dafür, dass sein Dorf nun mit der Außenwelt verbunden ist; der Bürgermeister von Gaza-Stadt wird angerufen.",
 "Tafel: Nach der Besetzung von Gaza und Westjordanland 1967 hätten die Palästinenser keine eigene Infrastruktur aufbauen dürfen.",
 "Ein Befragter dazu: Um an Informationen zu kommen, müsse man genau wissen, wie ein Netz arbeitet – am besten baue man es selbst.",
 "📌 Der Gedanke dahinter laut ihm: je mehr Wissen, desto mehr Kontrolle.",
 "🔗 " + AG + ": Telekommunikation – Bericht der Weltbank von 2016."], None),

("🎙 4 · Der 7. Oktober im Stützpunkt", "0:07", "0:09", "vor", [
 "Gespräch 4 – mehrere Stimmen schildern den 7. Oktober 2023 und die ersten Tage danach.",
 "Im Stützpunkt habe man nur eine Frage gehört: Was ist geschehen? Die Stunden seien nicht vergangen, als klar wurde, wie brutal die Hamas vorgegangen war.",
 "Der Film nennt eine Zahl: rund 1.200 Israelis ermordet, darunter 900 Zivilisten.",
 "Einspieler: Ein Kind bittet um Hilfe – der Vater sei nach Gaza verschleppt worden.",
 "Ein Befragter: Die Hamas habe ein Massaker verübt; er habe dem etwas entgegensetzen wollen, und das habe er nur in seiner Rolle beim Militär gekonnt.",
 "Einspieler (Sprecher im Transkript nicht genannt): Die Bilder würden sich dem Land auf Jahre einprägen; der Feind ermorde Frauen und Kinder in ihren Häusern.",
 "Ein Befragter: Anfangs habe man nicht gewusst, wie viele Tote es gab, auch nicht beim Nova-Festival. Als das Ausmaß klar wurde, habe die Vernichtung der Hamas verlockend geklungen – hineingehen, ausschalten, wieder gehen. Er habe sich auf ranghohe Hamas-Führer konzentriert; man sei ausgetrickst worden und sehr wütend gewesen.",
 "🔗 " + AG + ": Zahlen zum 7. Oktober."], "massstab"),

("🎙 5 · „Keine Unschuldigen“: die Tage danach", "0:09", "0:11", "vor", [
 "Gespräch 5 – Stimmen zur Stimmung in der Armee nach dem 7. Oktober, dazwischen zwei Einspieler.",
 "Ein Befragter: Nach dem 7. Oktober habe es immer geheißen, in Gaza gebe es keine Unschuldigen. Die Ansicht habe sich in der Armee verbreitet; plötzlich habe man ganze Gebäude zerstört, ohne dass darüber gesprochen wurde.",
 "Einspieler: Vor der Haustür stehe eine „Maschinerie des Bösen“; dafür sei eine ganze Nation verantwortlich; die Rede von einer ahnungslosen, unbeteiligten Zivilbevölkerung stimme nicht.",
 "📚 [Ergänzung] Der Wortlaut entspricht einer Aussage von Staatspräsident Isaac Herzog vom 12.10.2023; das Transkript nennt den Sprecher nicht. Herzog sagte später, das Zitat sei verkürzt worden (siehe " + AG + ").",
 "Einspieler (Sprecher nicht genannt ❓): Man werde stündlich zehn Hochhäuser in Gaza zerstören, bis die Geiseln frei sind.",
 "Ein Befragter: Zu Kriegsbeginn habe man auf alles Bomben geworfen; NAZA sei kein Thema gewesen, es sei darum gegangen, Gebäude zum Einsturz zu bringen. Man habe gesagt, Gaza müsse ausgelöscht werden – so habe man an diesem Tag empfunden.",
 "📌 Gaza sei zu einer „Fabrik für Ziele“ geworden: Tausende gezielte Tötungen, wie am Fließband.",
 "🔗 " + AG + ": Bombardierung der ersten Tage."], None),

("🎙 6 · Data-Science-Team: Wie „Lavender“ sucht", "0:11", "0:13", "ki", [
 "Gespräch 6 – ein Mitglied eines Data-Science-Teams, das Ziele mit künstlicher Intelligenz markierte; dazu erklärt eine zweite Stimme das Punktesystem ❓.",
 "Früher habe ein Nachrichtendienstoffizier die mühsame Arbeit erledigt; heute sammle ein Rechnersystem die Daten.",
 F + "Was genau übernimmt das System?" + AW + "Es schlägt Ziele vor, in Echtzeit. " + F + "Welche?" + AW + "Zielpersonen, also Menschen.",
 "Vorgehen laut ihm: Man habe untersucht, wie sich die Mobiltelefone von Hamas-Mitgliedern verhalten, und mit KI nach weiteren Telefonen mit ähnlichem Muster gesucht. " + F + "Wo lief die Suche?" + AW + "In der Allgemeinbevölkerung.",
 "Er nennt das eine klassische Aufgabe für maschinelles Lernen: ein Profil bilden und prüfen, ob etwas dazu passt – wie bei der Frage, ob ein Bild eine Katze oder einen Hund zeigt. 📌 Das sei „Lavender“ gewesen.",
 "Das „Werteblatt“: Bestimmte Merkmale erhöhen den Wert einer Person – zwei Punkte für Telefonate mit Hamas-Mitgliedern, mehr, wenn jemand im Telefon eines anderen mit dem Zusatz „Hamas“ gespeichert ist.",
 "Das System sei auf alle zwei Millionen Bewohner Gazas angewandt worden; etwa alle 30 Minuten sei eine Meldung mit Hamas-Mitgliedern gekommen, die bombardiert werden konnten.",
 "🔗 " + AG + ": Recherche von 2024 zu „Lavender“ und die Antwort der Armee."], None),

("🎙 7 · 60.000 bis 70.000 Nummern, 15 Prozent Irrtum", "0:13", "0:15", "ki", [
 "Gespräch 7 – Fortsetzung: wen das System traf und wie oft es irrte.",
 "Trotz einer gewissen NAZA-Zahl habe man ein ganzes Gebäude wegen eines rangniedrigen Mitglieds zerstören können; manche seien so unbedeutend gewesen, dass man nicht einmal wusste, wer sie waren.",
 F + "Wurden auch Menschen getötet, die Lavender markiert hatte, die aber nicht zur Hamas gehörten?" + AW + "Ja, ohne Zweifel. Sein Beispiel: Wer eine Bäckerei neben einem Ausbildungslager der Hamas betreibt, hat viele Verbindungen zu Mitgliedern.",
 F + "Wie viele Menschen hat Lavender markiert?" + AW + "60.000 bis 70.000. **Nachfrage:** Menschen?" + AW + "Nein, Telefonnummern. Jedes dieser georteten Telefone habe man bombardieren können.",
 "Die Merkmale seien so verwickelt, dass man kaum wisse, worauf eine Einstufung beruht. Das System habe viele Fehler gemacht – einmal einen 80-Jährigen markiert, einmal eine alte Frau; ihr Haus sei mit der Familie bombardiert worden.",
 "📌 Ein Nachrichtendienstoffizier habe gesagt, er nehme in Kauf, in 15 % der Fälle falschzuliegen; Lavender erkenne zu 85 %, ob ein Telefon einem Hamas-Mitglied gehört.",
 F + "Also waren mindestens 15 % nicht Hamas?" + AW + "Ja. Sie seien wissentlich markiert worden – mit 20 NAZA, also mit allen anderen im Haus.",
 "Eine Stimme hält dagegen [seine Sicht]: Die KI über Leben und Tod entscheiden zu lassen sei besser, als das jemandem zu überlassen, dessen Freund gerade von der Hamas getötet wurde.",
 "🔗 Nachgerechnet im " + AG + ": „Zahlen im Verhältnis“."], "markierte"),

("🎙 8 · Der Entwickler: „ein kleines Rädchen“", "0:15", "0:16", "ki", [
 "Gespräch 8 – der Entwickler wird nach seiner Verantwortung gefragt.",
 F + "Du hast also die Algorithmen entwickelt?" + AW + "Nicht allein, im Team.",
 "Es habe zu Tötungen in gewaltigem Ausmaß geführt. Er habe dafür viel Schulterklopfen bekommen: Er solle stolz sein, wie viele Ziele man dank ihm bombardieren konnte. Innerlich sei er damit nicht zurechtgekommen.",
 F + "Wie viele Menschen sind wegen deiner Entwicklung gestorben?" + AW + "Hunderte, wenn nicht Tausende; genau wisse er es nicht.",
 "Seine Einordnung [seine Sicht]: Getötet habe, wer die Bombe abwarf; der Analyst habe das Ziel markiert, der Feuerleitoffizier die Einsatzregeln bestimmt.",
 "**Einwand der Filmemacher:** Aber du hast das Werkzeug geschaffen, das die Massenbombardierung möglich machte." + AW + "📌 Er sei nur „ein kleines Rädchen“. Hätte er es nicht entwickelt, hätte es ein anderer getan."], None),

("🎙 9 · Nachts zu Hause: „Nachtlokalisierung“", "0:16", "0:20", "haus", [
 "Gespräch 9 – wie entschieden wurde, Zielpersonen zu Hause anzugreifen, und wie man ihre Wohnungen fand.",
 "Die Ausgangsfrage sei gewesen, wie man sie am besten tötet. Zwei Möglichkeiten habe es gegeben: nachts zu Hause – einschließlich aller Frauen und Kinder – oder dann, wenn sie sich versammeln.",
 "Der Befragte sagt, seine Abteilung sei gefragt worden, auch er selbst. 📌 Man habe sich auf nächtliche Angriffe geeinigt, weil die Erfolgsaussichten höher waren.",
 "Projekt „Nachtlokalisierung“: Ziel sei gewesen, jeden in Gaza aufzuspüren. **Nachfrage:** Jeden?" + AW + "Jeden mit einem Mobiltelefon.",
 "So gehe das laut ihm: Ein Telefon neben dem Bett sendet in Abständen ein Signal. Führt man die Signale eines halben Jahres Nacht für Nacht zusammen, ergeben sich die Wohnorte.",
 F + "Erfasst wurden die Kämpfer also nicht im Einsatz, sondern wenn sie heimgingen?" + AW + "Man habe ein weites Netz auswerfen wollen, um möglichst viele Ziele zu erfassen – Menge vor Güte. Das habe zu den Privathäusern geführt: Sie seien am leichtesten zu orten, über sie gebe es die meisten Daten (Rechnungen, Adresse) – und dort sei eben auch die Familie.",
 "Rechnung des Befragten: In Gaza gebe es nur einige Hundert militärische Standorte, aber viele Häuser. 40.000 Hamas-Kämpfer bedeuteten rund 40.000 Häuser.",
 "Die Grundeinheit der Systeme sei das Haus; jedes Wohngebäude in Gaza habe eine Seriennummer, das Stockwerk gebe man dazu an (Beispiel im Film: Gebäude 6351, 7. Stock).",
 "Man spüre sie zu Hause auf – in der eigenen Wohnung oder dort, wo sie sich mit einer Geliebten treffen.",
 "🔗 " + AG + ": Angriffe im Wohnhaus; Schätzungen zur Stärke der Hamas."], None),

("🎙 10 · „Where's Daddy“ und das Handy einer Zwölfjährigen", "0:20", "0:23", "haus", [
 "Gespräch 10 – mehrere Stimmen über das Abhören der Familien vor einem Angriff.",
 "„Where's Daddy“ sei ein Mechanismus, der meldet, wann ein Hamas-Mitglied heimkommt. Dafür habe man die Familie ausgespäht.",
 "Ein Befragter sagt, er habe sich in das Telefon einer Zwölfjährigen gehackt. Schreibe ein Kind der Mutter, der Vater sei gerade zurückgekommen, schlage das System an – wegen der Wörter für „Papa“ und „zurückkommen“.",
 "Einspieler (Sprecher nicht genannt): Man tue alles zum Schutz von Zivilisten, während der Feind sie als menschliche Schutzschilde missbrauche.",
 "Antwort eines Befragten [seine Sicht]: In einigen Fällen tue die Hamas das. Für Privathäuser sei die Behauptung aber abwegig und falsch – man bombardiere die Gesuchten dort, weil man sie dort finde; die Armee werde aus diesen Häusern nicht angegriffen.",
 F + "Weil es einfach ist?" + AW + "Ja, viel einfacher. " + F + "Wenn ihr eine Zwölfjährige sagen hört, der Vater sei zu Hause – tötet ihr sie dann auch?" + AW + "Ja.",
 "Man könne jeden Sensor eines Telefons einschalten, Ton aufnehmen und fotografieren. Telefone von Angehörigen seien genutzt worden, um vor dem Angriff in die Wohnung zu hören. Ein Befragter sagt, er habe so die letzten Augenblicke mitgehört: Auf seine Meldung, das Ziel sei zu hören, sei der Abwurf gefolgt – das habe die Arbeit „professioneller“ gemacht.",
 F + "Was war in den Häusern zu hören?" + AW + "Alltag: ein Fernseher, ein Gebet, ein Mann im Gespräch mit seiner Frau, im Hintergrund ein schreiendes Baby.",
 F + "An der Zerstörung wie vieler Gebäude warst du beteiligt?" + AW + "Hunderte.",
 F + "Wie kann man bombardieren, wenn man ein Baby hört?" + AW + "Die Grundstimmung sei Hass; das erklärte Ziel sei Zerstörung.",
 "🔗 " + AG + ": „Where's Daddy“; Schutzschilde."], None),

("🎙 11 · Eine Schicht: alle Kompaniechefs, 13 NAZA", "0:23", "0:24", "faelle", [
 "Gespräch 11 – eine Tafel, dann die Erinnerung an eine einzelne Schicht.",
 "Tafel: Innerhalb von drei Jahren habe Israel über 73.000 Palästinenser in Gaza getötet; Tausende Familien seien in ihren Häusern bombardiert worden. Dazu ein Nachrichten-Einspieler über Angriffe auf Gaza-Stadt.",
 "Der Befragte: In einer Schicht habe der Kommandeur gesagt, man habe alle Kompaniechefs der Hamas markiert – und alle ihre Häuser.",
 "Er selbst sei an einem Mann gewesen, dessen Haus mit 13 NAZA geführt war. Er habe gehört, wie dessen Kind fernsah. **Einwurf der Filmemacher:** Das Kind zählt als 1 NAZA, getötet habt ihr 13." + AW + "Ja, eine ganze Familie.",
 "Man habe nachts und zur selben Zeit bombardiert; danach sei geprüft worden, wer zu Hause war. 📌 Ergebnis laut ihm: Getötet wurden nur die Familien, Frauen und Kinder – die Kommandeure seien nicht daheim gewesen, sondern im Kampf. Es sei schiefgegangen.",
 "❓ Ort und Datum nennt der Film nicht."], None),

("🎙 12 · Das Selfie mit den zwei Töchtern", "0:24", "0:26", "faelle", [
 "Gespräch 12 – ein Befragter über einen Angriff, der bei ihm Spuren hinterlassen hat.",
 "Um das Haus einer Zielperson zu erkennen und den Winkel für den Angriff zu berechnen, habe er die Fotos auf dessen Telefon durchgesehen. Darunter: ein Selfie des Mannes mit seinen zwei lächelnden Töchtern auf dem Balkon.",
 "Als die Freigabe kam, habe der Mann die Wohnung schon verlassen – sein Telefon sei liegen geblieben. Die beiden Mädchen, drei und sechs Jahre alt, seien in der Wohnung gewesen.",
 "Er habe am Telefon eine Frau schreien hören, ihre Tochter verbrenne; sie habe um Rettung gefleht.",
 F + "Starben beide Mädchen?" + AW + "Ja. " + F + "Weißt du, was aus dem Vater wurde?" + AW + "Nein. Wen man töten wolle, der sei irgendwann tot – so laufe es meist.",
 "❓ Ort und Datum nennt der Film nicht."], None),

("🎙 13 · Anruf der Luftwaffe: Ist der Angriff freigegeben?", "0:26", "0:28", "faelle", [
 "Gespräch 13 – ein Angriff unter Zeitdruck.",
 "Die Luftwaffe habe über Lautsprecher bei „8200“ nachgefragt, ob der Angriff freigegeben sei. Die Systeme seien durcheinandergeraten, die Koordinaten nicht auffindbar gewesen; es sei schon 20:06 Uhr gewesen, geplant war 20 Uhr. Schließlich habe man grünes Licht gegeben.",
 "Am nächsten Tag habe man festgestellt: Die Zielperson und ihre Familie waren tot.",
 F + "Musstet ihr nachweisen, dass im Haus Waffen hergestellt wurden?" + AW + "Nein; man habe gewusst, dass das nicht der Fall war. Es sei sein Zuhause gewesen. 📌 Der Mann sei seit Langem kein aktives Hamas-Mitglied mehr gewesen – man habe trotzdem entschieden, ihn zu töten.",
 F + "Wie viele Kinder starben?" + AW + "Einige, nicht Dutzende – die Kinder einer Familie, vielleicht drei, vier, sechs.",
 "Einspieler aus den Nachrichten: Bislang seien 2.000 Ziele angegriffen worden.",
 "📚 [Ergänzung] „8200“ ist die Einheit des israelischen Militärgeheimdienstes für das Abhören und Auswerten von Fernmeldeverkehr."], None),

("🎙 14 · Die NAZA-Oberfläche: 20, 30, 300 – einmal 500", "0:28", "0:31", "begriff", [
 "Gespräch 14 – ein Befragter zeichnet auf, wie die Bildschirm-Oberfläche für NAZA aussieht; dann geht es um die höchsten Zahlen.",
 "Man klicke auf eine große Schaltfläche, dann erscheine die NAZA-Oberfläche: eine Karte des Viertels. Er habe eine vollständige Karte aller Gebäude in Gaza gehabt; ein Klick auf ein Haus zeige, wie viele Menschen ein Angriff treffen würde.",
 "Angezeigt werde es etwa so: Wohnung, Stockwerk, der Name des Bewohners und seine Familie – mit der Zahl der Kinder und der Ehefrau.",
 "Bei manchen Angriffen seien 20, 30, sogar 300 Menschen getötet worden.",
 F + "Unterscheidet NAZA zwischen Kindern und Erwachsenen?" + AW + "Nein. " + F + "Ein Baby ist 1 NAZA?" + AW + "Ja; er habe da nie unterschieden.",
 F + "Was war die höchste Opferzahl bei einem Luftschlag?" + AW + "Wie viele starben, wisse er nicht, weil das nie überprüft wurde. 📌 Einmal habe es aber die Freigabe gegeben, 500 Menschen zu töten – für eine einzige Zielperson. Die Filmemacher vergleichen: 500 Menschen, das sei eine israelische Kleinstadt.",
 "Es sei wie in einem Videospiel gewesen, weil alles aus der Ferne ablaufe.",
 "Ein Befragter erinnert sich an Angriffe mit 200 NAZA: Die Zielperson sei ranghoch gewesen, ihr Aufenthaltsort unbekannt; also habe man überall dort bombardiert, wo sie vorbeikommen konnte – in weitem Umkreis, das ganze Viertel.",
 "🔗 " + AG + ": Die Armee bestreitet, je einen Angriff mit erwarteten Hunderten toten Zivilisten geplant oder genehmigt zu haben."], "nazawerte"),

("🎙 15 · 20 NAZA als Richtwert", "0:31", "0:32", "begriff", [
 "Gespräch 15 – wie aus 20 NAZA eine Regel wurde, und eine Rechnung der Filmemacher.",
 "Irgendwann habe man jeden auf der Lavender-Liste mit 20 „Kollateralschäden“ bombardieren dürfen; 20 NAZA sei zum Richtwert geworden. Rangniedrige Hamas-Mitglieder habe man ohne Zögern ausgeschaltet – auf Befehl.",
 "**Einwand der Filmemacher:** Wenn man je Mitglied 20 Menschen töten darf und es Zehntausende Mitglieder sind …" + AW + "… dann vernichte man ganz Gaza; das stimme.",
 "📌 Er wisse nicht, was er mit dieser Erkenntnis anfangen solle; deshalb habe er irgendwann nicht weitermachen können.",
 "**Einwurf:** Aber du warst beteiligt." + AW + "Ja.",
 "🔗 Nachgerechnet im " + AG + ": „Zahlen im Verhältnis“."], None),

("🎙 16 · Ausbildungsfilm, zweite Bombe, „keine Araberhasser“", "0:32", "0:34", "selbst", [
 "Gespräch 16 – nach einem Einspieler geht es um das Selbstbild der Einheit.",
 "Einspieler (Ansprache an die Bürger Israels, Sprecher im Transkript nicht genannt ❓): Der Feind sei aus der Luft vernichtet worden – so siege das Gute über das Böse, das Licht über die Dunkelheit.",
 "Ein Befragter: In der Ausbildung habe man den Spielfilm „Eye in the Sky“ gezeigt; eine Einsatzzelle wie dort habe er selbst erlebt. Der Film habe zeigen sollen, dass das Vorgehen moralisch vertretbar ist – das habe er sich auch selbst eingeredet.",
 "Ein Befragter: Habe man jemanden getroffen und gesehen, dass er verletzt war, aber lebte, sei meist eine zweite Bombe gefolgt. Ob er je froh war, jemanden getötet zu haben, wisse er nicht.",
 "Ein Befragter [seine Sicht]: In seiner Einheit gebe es keine echten Araberhasser. Es sei eine Elite-Einheit, die meisten kämen aus Tel Aviv.",
 "**Einwand der Filmemacher:** Genau diese Leute seien die Israelis, die in den letzten zwei Jahren die meisten Araber getötet haben." + AW + "Ja. 📌 Er könne nur sagen, dass man den Auftrag erfülle.",
 "📚 [Ergänzung] „Eye in the Sky“ ist ein britischer Spielfilm von 2015 über einen Drohnenangriff, bei dem ein Kind in die Nähe des Ziels gerät."], None),

("🎙 17 · Tel Aviv: Hauptquartier, Mittagspause, „Speerspitze“", "0:34", "0:36", "selbst", [
 "Gespräch 17 – der Alltag neben den Angriffen.",
 "Tafel: Israels wichtigstes Militärhauptquartier liegt mitten in Tel Aviv.",
 "Ein Befragter: Er habe die Angriffe im Hauptquartier geplant, sei in den Pausen in der Stadt Mittag essen gegangen und dann zurückgekehrt; nach manchen Angriffen sei er mit Freunden ausgegangen.",
 "Im Bild: ein Schild in Tel Aviv, das die Tage seit der Verschleppung der Geiseln zählt (226) und ihre sofortige Rückkehr fordert.",
 "Ein Befragter: Nachrichtendienstoffiziere seien Israels soziale Elite – man gelte als links, aus Tel Aviv, obere Mittelschicht. Die Einheit sei sehr begehrt; 📌 das Militär nenne sie „die Speerspitze“.",
 "📚 [Ergänzung] 226 Tage nach dem 07.10.2023 ist der 20.05.2024 [eigene Rechnung]."], None),

("🎞 Rückblende: Tel Aviv und die Dörfer von 1948", "0:36", "0:39", "r", [
 "Einschub – Archivbilder zur Geschichte Tel Avivs, dann drei Tafeln.",
 "Archiv: Anfang des 20. Jahrhunderts wird der Grundstein der Stadt gelegt; ein Sprichwort sage, Tel Aviv sei aus dem Sand entstanden. Spätere Aufnahmen (1920er, 1940er) preisen die Stadt als die modernste der Welt, ohne alte Stadtteile.",
 "Tafel: Gaza und Tel Aviv liegen 60 Kilometer voneinander entfernt an derselben Küste.",
 "Tafel: Viele Bewohner Gazas stammen aus Dörfern, die 1948 entvölkert wurden.",
 "Tafel und Bild: Wo einst ein Viertel stand, ist in Tel Aviv heute ein Park; gezeigt wird das einzige Haus, das noch steht.",
 "📚 [Ergänzung] Tel Aviv wurde 1909 gegründet. Der im Archivton zitierte Satz „Wenn ihr wollt, ist es kein Märchen“ geht auf Theodor Herzl zurück (Roman „Altneuland“, 1902).",
 "❓ Welches Viertel und welcher Park gemeint sind, nennt das Transkript nicht.",
 "🔗 " + AG + ": Entfernung; Anteil der Flüchtlinge in Gaza."], None),

("🎙 18 · Die Zerstörung dokumentieren", "0:39", "0:40", "zerst", [
 "Gespräch 18 – ein Befragter, der die Zerstörung auf Karten festhielt.",
 "Die Armee habe irgendwann ganze Gebiete eingeebnet, Haus für Haus. Seine Aufgabe: auf einer Karte markieren, was noch steht – nicht vor Ort, sondern anhand von Drohnenaufnahmen.",
 "Täglich seien Häuser nur um der Zerstörung willen zerstört worden, Hunderte, Straßenzug um Straßenzug. In seiner Einheit habe das als strategisches Vorgehen gegolten.",
 "📌 Die Vorgabe laut ihm: alles so schnell wie möglich zerstören, bevor Israel international an Legitimität verliert.",
 "Man habe das Gebiet von Gebäuden „gesäubert“ (sein Wort); danach sehe es aus, als habe dort nie jemand gelebt.",
 "Einspieler aus den Nachrichten: ein Jahr Krieg – 367 Tage nach dem 7. Oktober seien noch 101 Geiseln, tot oder lebendig, in der Gewalt der Hamas.",
 "Ein Befragter: Die Armee mache alles platt, damit die Menschen nirgendwohin zurückkehren können.",
 "🔗 " + AG + ": Satellitenauswertung der Vereinten Nationen (Verlauf als Diagramm)."], None),

("🎙 19 · Nach Süden drängen, Häuser niederbrennen", "0:40", "0:42", "zerst", [
 "Gespräch 19 – ein Befragter, der selbst in Gaza eingesetzt war.",
 "Mit ranghohen Amtsträgern sei es darum gegangen, die gesamte Bevölkerung aus dem Norden Gazas in den Süden zu bewegen – ohne Rückkehr, mit größtmöglichem militärischem Druck.",
 "📌 Man habe jedes Haus niedergebrannt, um sicherzugehen, dass niemand zurückkehrt – mit dem, was im Haus zu finden war. Ein Kommandeur habe einmal einen „Rekord“ gemeldet: ein Haus in acht Minuten.",
 "**Einwurf der Filmemacher:** Die meisten Befragten aus Nachrichtendienst und Verwaltung waren nicht selbst in Gaza." + AW + "Es gebe beides: einen kleinen Kommandoposten in Gaza, der mit Einheiten außerhalb zusammenarbeitet.",
 "Das Viertel Rimal in Gaza-Stadt habe ausgesehen wie Tel Aviv – Glasfassaden, Strandhotels. Als er dort war, habe es gewirkt wie ein Schlachtfeld im Film.",
 "In den Häusern habe man Fotoalben und Schulhefte gefunden. Sein Fazit: Man habe Geschichte ausgelöscht – ganze Familien seien den Bomben zum Opfer gefallen, und was sie hinterließen, habe man verbrannt.",
 "🔗 " + AG + ": Haaretz-Bericht vom Januar 2024; Zahlen zur Vertreibung."], None),

("🎙 20 · Die Karte der Quadrate: 25, 50, 75 Prozent", "0:42", "0:47", "zerst", [
 "Gespräch 20 – ein Befragter zeichnet die Karte, nach der Viertel bombardiert wurden, und rechnet mit den Filmemachern nach.",
 "Ein Viertel werde in viele kleine Quadrate geteilt. Das System zeige je Quadrat, wie viele der ursprünglichen Bewohner noch da sind: Wo viele ihre Häuser geräumt haben, verbleiben 25 %; wo einige gingen, 50 %; wo kaum jemand ging, 75 %.",
 "Ganz Gaza sei so eingeteilt gewesen, mit Farben: grün, gelb, rot; 100 % war weiß. Der Süden sei violett gewesen – 300 %, weil alle dorthin gingen.",
 "📌 Der Befehl laut ihm: Gebäude in den Quadraten bombardieren, die nach dem Algorithmus zu 75 % verlassen und zu 25 % noch bewohnt waren. Je Gebäude seien fünf bis zehn Minuten veranschlagt gewesen.",
 F + "Du weißt also nicht, wer noch drin ist?" + AW + "Nein, und auch nicht, was danach geschieht. " + F + "Nach dem Motto: Wir haben sie aufgefordert zu gehen, also ihr Problem?" + AW + "Ja.",
 F + "Und wer nicht wegkann – Menschen mit Behinderung oder solche mit zu viel Angst?" + AW + "Denen wünsche er Glück.",
 "Rechnung am Zeichenblatt: Häuser mit vier Stockwerken, je Stockwerk zwei Wohnungen, also etwa acht Wohnungen je Gebäude; fünf Menschen je Wohnung; acht Gebäude (es seien eher mehr gewesen) – zusammen 320 Menschen. Bei 25 % Verbleib: 80 Tote.",
 "Sein Kommentar: Das sei viel – 80 in nur einem Viertel; man habe an fünf bis zehn weiteren gearbeitet. " + F + "Was genau wurde bombardiert?" + AW + "Alles.",
 "❓ Für diese Karte und diesen Befehl gibt es außerhalb des Films keine Quelle – siehe " + AG + "."], "rechnung"),

("🎙 21 · Die gedachte Linie", "0:47", "0:50", "zone", [
 "Gespräch 21 – ein Befragter mit Blick auf eine Zone, die Soldaten in einem zerstörten Wohnviertel hielten.",
 F + "Ihr zerstört Viertel – versuchen die Bewohner zurückzukehren?" + AW + "Ja, natürlich. Es sei kein Tag vergangen, ohne dass jemand getötet wurde.",
 "Man habe eine gedachte Linie festgelegt, hinter der die eigene Zone beginnt. " + F + "Woher soll ein Bewohner wissen, wo sie verläuft?" + AW + "Er lerne es „auf die harte Tour“ – durch Blutzoll. Flugblätter oder Markierungen habe es nicht gegeben.",
 "📌 Das heiße: Wer die Zone betritt, muss sterben.",
 "Er habe aus der Ferne mit Überwachungsgerät zugesehen: Menschen hätten sich gebückt, um Kleidung aus den Trümmern eines Hauses zu holen; kein Soldat sei in Gefahr gewesen. Sie seien getötet worden.",
 F + "Wie viele töteten deine Soldaten auf diese Weise?" + AW + "140. Bewaffnet sei nie jemand gewesen; für die Einheit hätten sie als Terroristen gegolten – wie alle, bei denen man entschied, sie zu töten.",
 "Er schildert einen Jungen, der in die Zone kam und nichts Schlimmes tat; er sei von einer Drohne aus getötet worden.",
 "Die Toten seien nicht geborgen worden; er habe über die Kameras gesehen, dass Hunde an ihnen fraßen. Den Anblick habe er nicht ertragen, andere hätten zugesehen.",
 F + "Wolltest du die Angriffe aufhalten?" + AW + "Das sei nicht erlaubt und nicht seine Rolle; die sei rein technisch – moralische Grundsätze solle er nicht anführen.",
 "🔗 " + AG + ": Haaretz-Bericht vom Dezember 2024 und die Antwort der Armee."], None),

("🎙 22 · Drohnen, Tote, Massengräber", "0:50", "0:52", "zone", [
 "Gespräch 22 – weitere Stimmen aus derselben Lage.",
 "Täglich seien Menschen, die in die Zone kamen, mit Drohnen getötet worden. " + F + "Menschen ohne Waffen?" + AW + "Die Frage nach der Bewaffnung spiele keine Rolle; Bewaffnete habe er nur ein einziges Mal gesehen.",
 F + "Wer waren die Dutzenden, die Sie getötet haben?" + AW + "Hunderte.",
 "Ein Befragter: Er habe von der Drohne aus Kleinkinder zwischen drei Toten gesehen – Menschen, die man bei ihrer Ankunft getötet habe. Das vergesse er nie.",
 "Ein Befragter: Gaza sei voller Leichen. Er habe Massengräber gesehen – eher Gruben voller Regenwasser, in denen sich Tote stapeln. 📌 Und man füge ständig neue hinzu.",
 F + "Warum tötet ihr sie?" + AW + "Er wisse es nicht."], None),

("🎙 23 · Kein Essen im Norden", "0:52", "0:53", "zone", [
 "Gespräch 23 – zwei Einspieler aus der Politik, dann eine Aussage zum Zweck der Blockade.",
 "Einspieler: Seit Monaten erwäge Israel einen Plan, die Abwanderung aus Gaza zu fördern.",
 "Einspieler: Man habe entschieden, ab diesem Morgen den Warenverkehr nach Gaza zu stoppen.",
 "Ein Befragter: Man habe ihnen gesagt, das sei der einzige Weg, den Norden Gazas von den Bewohnern zu „säubern“ (zitiertes Wort): Ist dort kein Leben möglich, ziehen sie dorthin, wo es möglich ist; sie bräuchten einen Anreiz, ihre Häuser zu verlassen.",
 F + "Also kein Essen im Norden, nur im Süden?" + AW + "Ja.",
 "📚 [Ergänzung] Der zweite Einspieler entspricht der Mitteilung des Büros des Premierministers vom 02.03.2025; als Grund nannte es die Ablehnung eines Vermittlungsvorschlags durch die Hamas (siehe " + AG + ")."], None),

("🎙 24 · Brücke, Tal, Scharfschützen", "0:53", "0:56", "zone", [
 "Gespräch 24 – ein Befragter, der eine Lebensmittelausgabe am Bildschirm beobachtete.",
 "Die Bewohner hätten über eine Brücke gehen müssen, die zur Ausgabe führte; wer davon abwich, sei erschossen worden. Durch ein Tal seien Menschen gerannt, um schneller an Essen zu kommen – Scharfschützen hätten auf sie geschossen.",
 "Er sagt, es sei „wie ein Spiel“ und „lustig“ gewesen; die Schützen seien kaum hinterhergekommen.",
 "Wer aus der Schlange trat, sei erschossen worden; man habe nicht alle getroffen. 📌 So hätten die Einsatzregeln gelautet.",
 F + "Beschreibst du da nicht Massenmord?" + AW + "Er wisse nicht, wie viele starben. Am Bildschirm habe er einen fallen sehen, dann den nächsten. An manchen Tagen seien es 16 gewesen, an anderen 20, an manchen sechs.",
 "Die Schützen seien weit entfernt gewesen; die Getroffenen seien im Lauf nach vorn gefallen, die Toten hätten übereinander gelegen.",
 "🔗 " + AG + ": Zahlen des UN-Menschenrechtsbüros; Antworten von Armee, Regierung und Betreiber der Ausgabestellen."], "essen"),

("🎙 25 · Drei Teams an der Essensausgabe", "0:56", "0:57", "zone", [
 "Gespräch 25 – ein Befragter, der die Ausgabe mit der Kamera verfolgte.",
 "Jeden Morgen seien Menschen gekommen, wenn das Essen verteilt wurde. Drei Teams von Soldaten hätten auf sie geschossen – er spricht von einem Massaker an der Bevölkerung. Seine Kamera habe alles aufgezeichnet.",
 "Er beschreibt eine unüberschaubare Menge, die auf das Essen zulief.",
 "Sein Team habe einen oder zwei getötet, manchmal weit mehr; Zahlen nenne er lieber nicht – manchmal zweistellig. " + F + "An einem Tag?" + AW + "In einer Stunde.",
 F + "Was denken die Schützen dabei?" + AW + "Dass dort niemand entlang darf und deshalb erschossen werden kann. 📌 Innerlich sei dann alles abgeschaltet."], None),

("🎙 26 · „Was bin dann ich?“", "0:57", "0:58", "selbst", [
 "Gespräch 26 – ein Befragter über seine Einheit und über sich selbst.",
 "Er sagt, er erspare dem Fragenden vieles; manches dürfe er nicht erzählen.",
 "Er habe zu den Besten gehört und hart gearbeitet, um in die Einheit zu kommen; nur wenige schafften es, andere träumten davon.",
 "Zur Frage, warum niemand etwas sagte: Er sei mit der israelischen Sichtweise aufgewachsen und als Kind in Polen gewesen. Damals habe er sich gefragt, wie die Deutschen damit leben konnten, und sie für abgrundtief böse gehalten.",
 "📌 Heute verstehe er, wie man ein Haus sprengen und danach zum Psychologiestudium zurückkehren kann. Die Nazis seien für ihn weiter böse – aber was sei dann er?",
 "📚 [Ergänzung] Den Vergleich zieht der Befragte selbst; er steht hier als seine Aussage, nicht als Einordnung."], None),

("🎙 27 · „Wir müssen den Regeln folgen“", "0:58", "0:59", "selbst", [
 "Gespräch 27 – ein Befragter verteidigt das Vorgehen; eine zweite Stimme sieht es anders ❓.",
 "Seine Begründung [seine Sicht]: Man müsse den Regeln folgen, um zu überleben; man sei Soldat.",
 "**Einwand der Filmemacher:** Überleben? Es gehe um weit entfernte Scharfschützen, die hungrige Menschen töten." + AW + "Das sei Kampf gegen den Feind. " + F + "Sind diese hungrigen Leute Feinde?" + AW + "Ja; er schäme sich nicht, das zu bejahen, und er tue das nicht ohne Grund.",
 "Andere Stimme: Wenn ständig davon die Rede sei, Gaza auszulöschen, töteten Soldaten am Ende unschuldige Menschen.",
 "Der Erste weiter [seine Sicht]: Man gehe so vor, damit sie sich nicht wieder erheben können; das ergebe Sinn. Sie hielten sich nicht an die Regeln, obwohl sie sie kennten. **Nachfrage:** Und wer sie missachtet, stirbt?" + AW + "Ja.",
 "📌 Die israelische Gesellschaft befürworte dieses Handeln, sagt er. Im Bild: ein Plakat mit der Losung, nur gemeinsam werde man gewinnen."], None),

("🎙 28 · „Ist das für dich Völkermord?“", "0:59", "1:01", "selbst", [
 "Gespräch 28 – die Filmemacher stellen die Frage offen.",
 F + "Ist das für dich Völkermord?" + AW + "Ja, absolut. " + F + "Heißt das, du warst an einem Genozid beteiligt?" + AW + "Ja, er glaube schon.",
 "📌 Seine Begründung [seine Sicht]: Auch wenn man es NAZA nenne, sei es vorsätzliche Tötung. Man könne nicht sagen, es sei keine Absicht gewesen – die Person sei da gewesen, und man habe sie töten wollen, auch die Kinder.",
 F + "Gab es einen Moment, der dich verändert hat?" + AW + "Leider nicht. " + F + "Warum „leider“?" + AW + "Er sei enttäuscht, Teil des Systems gewesen zu sein, ohne es zu hinterfragen oder sich zu wehren.",
 "🔗 " + AG + ": Ob Völkermord vorliegt, ist rechtlich nicht entschieden – Stand der Verfahren und Antwort Israels."], None),

("🎙 29 · „Es macht Spaß“", "1:01", "1:03", "selbst", [
 "Gespräch 29 – ein Befragter beschreibt den Reiz der Arbeit.",
 "Die Hormone spielten verrückt, man schlafe nicht – und habe Spaß. **Nachfrage:** Spaß, obwohl Krieg ist?" + AW + "Unbedingt. Manche hätten Eskalationen sehr genossen: Der Auftrag sei klar, man erfülle ihn konzentriert und habe das Gefühl, etwas zu bewirken.",
 F + "Was hast du am meisten genossen?" + AW + "Erfolgreiche Angriffe.",
 F + "Denkst du an die Menschen in den zerbombten Gebäuden?" + AW + "Gar nicht. " + F + "Weil du sie nicht als Menschen betrachtest?" + AW + "Nein – weil man über diese Dinge einfach nicht sprach. Psychologen hätten über die Einsätze reden wollen; das sei nicht nötig gewesen.",
 F + "Wie viele Menschen sind bei deinen Einsätzen getötet worden?" + AW + "📌 Mehrere Tausend. " + F + "Und niemand hatte Zweifel?" + AW + "Niemand."], None),

("🎞 Einschub: Gedenktag und Haftbefehle", "1:03", "1:05", "polit", [
 "Einschub – Bilder vom Holocaust-Gedenktag in Israel und aus der Cinemathek Tel Aviv (Hommage an den Regisseur Claude Lanzmann), dazu zwei Einspieler.",
 "Einspieler (Sprecher nicht genannt ❓): 80 Jahre nach dem Holocaust wollten internationale Organisationen, die einen weiteren verhindern sollen, dem jüdischen Staat das Recht auf Selbstverteidigung absprechen.",
 "Einspieler aus den Nachrichten: internationale Haftbefehle gegen Premierminister Netanjahu. Genannt werden die Vorwürfe: Aushungern als Mittel der Kriegsführung (Kriegsverbrechen), Behinderung von humanitärer Hilfe und medizinischer Versorgung, Mord und Verfolgung von Zivilisten (Verbrechen gegen die Menschlichkeit), gezielte Angriffe auf Zivilisten (Kriegsverbrechen).",
 "📚 [Ergänzung] Claude Lanzmann drehte den Dokumentarfilm „Shoah“ (1985), der ganz auf Gesprächen mit Zeugen beruht.",
 "🔗 " + AG + ": Haftbefehle vom 21.11.2024 – auch gegen einen Kommandeur der Hamas."], None),

("🎙 30 · „Bibis Abteilung“", "1:05", "1:08", "polit", [
 "Gespräch 30 – ein Angehöriger einer Abteilung für „politische Aufklärung“.",
 "Einstieg: Je mehr Kriegsverbrechen man begangen habe, desto stärker sei der Druck geworden. Seine Abteilung habe vor allem eine politische Rolle; von ihrer Arbeit hingen alle anderen ab.",
 "Palästinenser, die durch Angriffe der Armee zu Schaden kamen und vor internationalen Stellen Gerechtigkeit für ihre Angehörigen suchten, habe der Sicherheitsapparat als Bedrohung eingestuft und so behandelt. " + F + "Ihr habt Opfer von Kriegsverbrechen ausgespäht?" + AW + "Ja.",
 "📌 Man habe ihre Anträge in Den Haag vereitelt, indem man die Antragsteller belastete – gesucht habe man zum Beispiel nach außerehelichen oder gleichgeschlechtlichen Beziehungen. " + F + "Wurden deshalb Fälle zurückgezogen?" + AW + "Eindeutig ja.",
 "In der Abteilung gelte jede diplomatische Tätigkeit von Palästinensern als Sicherheitsbedrohung. Überwacht werde jede Verbindung zu internationalen Amtsträgern; manche Offiziere sprächen kein Arabisch und hörten nur englische Gespräche ab.",
 "Man habe sie „Bibis Abteilung“ genannt: Sie habe Informationen für den Premierminister gesammelt und sei darüber unterrichtet worden, was ihn interessiert. Der Gedanke: Israel solle ohne Druck von außen handeln können – die internationale Legitimität stärken, um den Krieg fortzusetzen.",
 "Seine Deutung [seine Sicht]: Oberstes Ziel des Premierministers sei, einen Palästinenserstaat zu verhindern. Intern habe man das „Friedensvereitelung“ genannt – einerseits keine politische Perspektive entstehen lassen, andererseits das normale Leben in Israel bewahren.",
 "🔗 " + AG + ": Recherche von 2024 zur Überwachung des Strafgerichtshofs und die Antwort der Regierung; der Kern dieser Aussage bleibt offen ❓."], None),

("🎞 Archiv: Netanjahu erklärt, was Terrorismus ist", "1:08", "1:09", "polit", [
 "Einschub – ein Fernsehauftritt Benjamin Netanjahus als Herausgeber des Buchs „Terrorism: How the West Can Win“.",
 "Auf die Frage nach seiner Definition antwortet er sinngemäß: Terrorismus sei der planmäßige, gezielte Angriff auf Unschuldige und Zivilisten – sie zu ermorden, zu verstümmeln und zu bedrohen –, um politische Ziele zu verfolgen.",
 "Der Film lässt die Definition ohne Kommentar stehen und geht zum nächsten Gespräch über.",
 "📚 [Ergänzung] Das Buch erschien 1986; Netanjahu war damals Israels Botschafter bei den Vereinten Nationen.",
 "🔗 " + AG + ": Buch und Wortlaut der Definition."], None),

("🎙 31 · Ein Freitag: fünf Familien, System „Homeland“", "1:09", "1:11", "faelle", [
 "Gespräch 31 – ein Befragter, der einen Angriff über die Telefone der Familie mitverfolgte.",
 "An einem Freitag habe er darauf gewartet, dass ein Mann sagt, er sei zu Hause. Im Haus seien etwa fünf Familien gewesen – seine Kinder und die seines Bruders, darunter kleine Kinder unter zehn Jahren und eine Tochter im Jugendalter.",
 F + "Ihr habt mit dem Tod aller gerechnet?" + AW + "Ja.",
 "Er habe danach ihre Stimmen gehört, Weinen und Schreien – und wie der Mann versuchte, Angehörige aus den Trümmern zu ziehen. " + F + "Wie heißt das System, in dem du mitgehört hast?" + AW + "„Homeland“.",
 "Am nächsten Tag habe er gehört, wie die Schwestern des Mannes berichteten, die Mutter und die Kinder seien tot.",
 "Danach habe er mit dem Offizier für die Zielauswahl eine Zigarette geraucht und gefragt, wie der damit umgehe. 📌 Dessen Antwort: Man müsse dem System vertrauen. Sein eigener Schluss: Misstraue er dem System, breche alles zusammen – also vertraue er und tue seine Arbeit.",
 "❓ Der Befragte sagt an einer Stelle, man habe sich „auf Zivilisten konzentriert“ – ob damit die Auswahl der Ziele oder das Abhören gemeint ist, bleibt im Transkript unklar."], None),

("🎬 Schluss: Aufnahmen aus Gaza und die Antwort der Armee", "1:11", "1:17", "r", [
 "Schluss – der Film endet ohne weitere Gespräche: mit Aufnahmen aus Gaza und drei Tafeln.",
 "Aufnahmen aus Gaza, Oktober bis November 2023: Nach einem Angriff ruft ein Vater nach seinen Kindern; Umstehende sagen, der Jüngste sei tot.",
 "Tafel: Israel töte weiterhin palästinensische Zivilisten in Gaza.",
 "Tafel: Der Film stützt sich auf Enthüllungen, die +972 Magazine, Local Call und The Guardian zwischen 2023 und 2025 zuerst veröffentlicht haben.",
 "📌 Tafel zur Stellungnahme der israelischen Armee vom 01.10.2026: Der Film vermittle ein falsches und irreführendes Bild der Zielauswahl und lasse die Vorsichtsmaßnahmen zum Schutz von Zivilisten außer Acht. Die Armee bestreitet, je einen Luftangriff geplant oder genehmigt zu haben, bei dem sie mit Hunderten toten Zivilisten rechnete; ein Sprecher sagte, sie habe menschlich gehandelt und tue das weiterhin.",
 "📚 [Ergänzung] Die Armee kommt im Film nur an dieser Stelle zu Wort. Ihre früheren Antworten auf die einzelnen Recherchen stehen im " + AG + " neben den Aussagen."], None),
]
