"""A-10 Geschichten aus Wikihausen: Marken an den Abgleich-Punkten der Folge `kremer` (#123, 04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat. Gesundheitsthema: keine Empfehlung.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/wikihausen/marken_wikihausen.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken

M = {
 "Moderator: Inzwischen sei": "g",          # PEI-Sicherheitsbericht führt Verdachtsmeldungen und seltene schwere Nebenwirkungen auf
 "Moderator: Die Regierung habe": "o",      # STIKO passte Empfehlungen an; Sperrungen ohne geprüfte Quelle
 "Soldaten klagten": "g",                   # Bundesverwaltungsgericht, 07.07.2022 (Anträge zurückgewiesen)
 "Rechtlich seien es Impfstoffe": "t",      # Kommissionsrichtlinie 2009/120/EG trifft zu; Zulassungsanforderungen laut WD ohne grundsätzlichen Unterschied
 "Das PEI habe die erste Studie": "t",      # Genehmigung 22.04.2020 belegt; BioNTech: präklinische Studien abgeschlossen
 "Der Vertrag zwischen Pfizer": "o",        # durch die geprüften Quellen nicht belegt
 "Die Hersteller hätten den Weg": "g",      # deckt sich mit dem Bewertungsbericht der EMA
 "Im Bewertungsbericht stehe": "t",         # Auflagen und Wirkmechanismus belegt; zur Patentfrage nichts
 "Segers Aufsatz halte": "t",               # Aufsatz belegt, als Hypothese formuliert; Blogbeitrag nicht geprüft
 "Moderator: Menschen seien": "g",          # 573 anerkannte dauerhafte Impfschäden (Stand April 2025)
 "Die Zulassung Ende 2020": "t",            # bedingte Zulassung mit Auflagen; 2022 Standardzulassung
 "„Finger weg von modRNA“": "u",            # PEI: positives Nutzen-Risiko-Verhältnis; Fallzahlen weichen von der Veröffentlichung ab
 "(Zur Einordnung von": "t",                # Herzmuskelentzündung als Nebenwirkung belegt, laut PEI sehr selten
 "Beim RNA-Arzneimittel von 2018": "t",     # Onpattro, alle drei Wochen belegt; Vielfaches ohne Gegenrechnung; Nebenwirkungen laut EMA auch andere
 "Ein mRNA-Grippeimpfstoff": "t",           # Zulassung belegt; Sterbefälle 102 gegen 97, je 0,3 %
 "Australische Arbeiten": "o",              # Arbeiten belegt; „über 1000 Tage“ ohne geprüfte Quelle
 "Die Zulassungsstudie sei nur": "g",       # „observer-blinded“ laut Veröffentlichung
 "Brook Jackson habe": "t",                 # BMJ-Bericht belegt Meldung und Entlassung; Umfang der Entblindung nicht; Klage abgewiesen
 "Mit einem starken Lösemittel": "t",       # einzelne Laborarbeiten mit höheren Werten; laut PEI alle Chargen im Grenzwert
 "Die abgewandelte RNA": "t",               # versetztes Ablesen belegt; laut den Autoren keine schädlichen Folgen berichtet
}
TOP = ["Rechtlich seien es Impfstoffe", "Die Hersteller hätten den Weg", "Segers Aufsatz halte", "Die Zulassung Ende 2020",
       "„Finger weg von modRNA“", "Beim RNA-Arzneimittel von 2018", "Die Zulassungsstudie sei nur", "Die abgewandelte RNA"]
# nach Inhalt umsortiert (der Umbau hatte nach der Fundstelle sortiert)
THEMA = {"Moderator: Menschen seien": "Rahmen & Organisatorisches", "Die Zulassung Ende 2020": "Zulassung & Behörden",
         "Beim RNA-Arzneimittel von 2018": "Fetthüllen (LNP)", "Die abgewandelte RNA": "modRNA & Wirkweise"}
KURZ = ["**Anlass:** Ein Fachaufsatz von Falko Seger und Mitautoren beschreibt die Fetthüllen der mRNA-Impfstoffe (Lipid-Nanopartikel) als eigenes Risiko.",
        "**Kremers Widerspruch:** In der verwendeten Menge seien die Hüllstoffe wenig bedenklich – „die Dosis macht das Gift“; ein seit 2018 zugelassenes RNA-Arzneimittel enthalte ein Vielfaches davon [seine Sicht].",
        "**Sein Hauptpunkt:** Das Problem liege in der modRNA selbst und in Lücken der Zulassung: Wechsel des Herstellverfahrens, Zeitdruck 2020, nur beobachterverblindete Studie [seine Sicht].",
        "**Daneben:** Sein Schluss „Finger weg von modRNA“ steht im Gegensatz zur Bewertung von EMA, PEI und STIKO, die Nutzen und Risiko der zugelassenen Impfstoffe positiv bewerten 📚. Der Moderator überlässt das Urteil den Zuschauern."]
DAZU = [("Kremers Fazit", "Verdachtsmeldungen 2")]
marken('wikihausen', 'kremer', M, TOP, THEMA, KURZ, DAZU)
