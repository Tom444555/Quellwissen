"""A-13 Gerald Hüther: Marken an den Abgleich-Punkten der Folge `ungeskriptet` (04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/huether/marken_huether.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken
Q = sys.argv[1] if len(sys.argv) > 1 else 'quelle/gruenwissen.html'

# ---------- Gespräch bei „ungeskriptet“ (24 Punkte) ----------
M = {
 "Die genetischen Anlagen": "t",              # älteste Homo-sapiens-Funde rund 300.000 Jahre; Gene selbst nicht abgeglichen
 "Das Humangenom": "g",                       # rund 19.000–20.000 Gene, C. elegans über 19.000
 "Erbsen lernten": "t",                       # Studie 2016; Wiederholung 2020 ohne Beleg
 "Eine Leberzelle": "g",                      # iPS-Zellen, Nobelpreis 2012
 "Ben (nach Peterson)": "t",                  # Serotonin bei Krebsen; beim Menschen verteilte Regionen, kein einzelnes Organ
 "Das kürzlich nachgewiesene": "t",           # Schaltkreis statt Zentrum; Widerlegung nicht gefunden
 "Das Hirn baue sich": "g",                   # Neuroplastizität belegt
 "Ein EU-Großprojekt": "t",                   # Human Brain Project 2013–2023; Ziel „alle Verknüpfungen“ nicht so beschrieben
 "„Deshalb fühlst du dich schlecht“": "o",    # Titel; rechts nur Zahlen zu AU-Tagen
 "Zwei angeborene Grundbedürfnisse": "t",     # Selbstbestimmungstheorie nennt drei, zwei davon ähnlich
 "Kinder wurden in der Corona-Zeit": "t",     # Kita-Schließungen nachträglich als nicht notwendig bezeichnet; Spielplätze nicht ausgewertet
 "Hierarchie, Sesshaftigkeit": "t",           # Ackerbau vor rund 11.500 Jahren; Hierarchie und Besitz nicht geprüft
 "Loben und Belohnen": "t",                   # greifbare Belohnungen senken Motivation, verbales Lob eher nicht
 "Wer sich selbst mag": "u",                  # Abhängigkeit multifaktoriell, erblicher Anteil rund 50 %
 "Verhalten ändere man nicht": "u",           # Leitlinie: Verhaltenstherapie wirksam
 "Viele Menschen kämen": "t",                 # Anstieg psychisch bedingter Erwerbsminderungsrenten; Deutung nicht prüfbar
 "Junge Menschen, Smartphone": "o",           # keine prüfbare Aussage; rechts nur Verordnungszahlen
 "Kein Kind solle": "o",                      # Forderung; rechts Zahlen zu Nichtschwimmern
 "Gemeinschaften verlören": "t",              # Einsamkeit über dem Wert von 2017, seit 2020 gesunken
 "Ben: Unternehmer klagten": "t",             # geringe Bindung laut Gallup; Grund „gemeinsames Anliegen“ nicht geprüft
 "Tulln an der Donau": "g",
 "Akademie für Potentialentfaltung": "g",     # laut Selbstdarstellung
 "Flucht über die ČSSR": "o",                 # rechts nur Statistik 1979; der Weg selbst nicht geprüft
 "Hüther: Studium in der DDR": "g",           # Leipzig, MPI Göttingen 1979–1989
}
TOP = ["Das Humangenom", "Das Hirn baue sich", "Zwei angeborene Grundbedürfnisse", "Hierarchie, Sesshaftigkeit",
       "Loben und Belohnen", "Wer sich selbst mag", "Ben: Unternehmer klagten", "Flucht über die ČSSR"]
THEMA = {"„Deshalb fühlst du dich schlecht“": "Potenzial, Selbstwert & Glück"}
KURZ = ["**Selbstorganisation:** Lebende Systeme – auch das Gehirn – streben nach Kohärenz; gefundene Lösungen, auch ungünstige wie „Ich bin zu doof für Mathe“, werden als Nervenbahnen gefestigt [seine Sicht]. Dass sich das Gehirn lebenslang umbaut, zeigen Studien zur Neuroplastizität.",
        "**Kinder:** Verbundenheit und Gestalten seien die zwei Grundbedürfnisse; wer Kinder zum Objekt von Belehrung, Bewertung oder Lob macht, verletze beide – besser einladen, ermutigen, inspirieren [seine Sicht]. Die Selbstbestimmungstheorie nennt drei Grundbedürfnisse: Autonomie, Kompetenz und Eingebundenheit.",
        "**Regeln und Kultur:** Am Dorfweiher und einem abgesägten Kletterbaum kritisiert Hüther Überregulierung; Ben hält Haftungsangst dagegen und schlägt Schwimmkurse statt Schilder vor. Gene seien ein Orchester, Hierarchie eine 10.000 Jahre alte Erzählung [seine Sicht].",
        "**Haltung und Herkunft:** Wer sich selbst schadet, möge sich selbst nicht; eine Haltung könne nur jeder selbst ändern [seine Sicht] – Fachstellen sehen Sucht als multifaktoriell und Psychotherapie als wirksam. Zum Schluss erzählt er, wie er mit selbstgebauten Stempeln aus der DDR floh."]
DAZU = [("Glück ohne Endzustand", "Lebenszufriedenheit"), ("Im Sumpf", "Verordnete Tagesdosen"),
        ("Kompetenz und Verbundenheit", "Erwachsene mit erhöhter"), ("Über Belgrad", "Übersiedler"),
        ("Teams: starker Chef", "Emotionale Bindung")]
marken('huether', 'ungeskriptet', M, TOP, THEMA, KURZ, DAZU, Q=Q)
