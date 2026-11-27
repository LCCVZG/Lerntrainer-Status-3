"""Weitere Boss-Einsätze: 12 Standard- und 8 Experten-Fälle (EDAIC-A/B-Niveau)."""
from qlib import *

SSC = "Surviving Sepsis Campaign Guidelines 2021 (Evans et al., Crit Care Med 2021)"
LAST = "AAGBI Safety Guideline: Management of Severe Local Anaesthetic Toxicity; DGAI-Handlungsempfehlung Lokalanästhetika-Intoxikation"
MH = "S1-Leitlinie Therapie der malignen Hyperthermie (DGAI, AWMF 001-008); EMHG-Empfehlungen"
HSE = "S2k-Leitlinie Hypertensive Schwangerschaftserkrankungen (DGGG, AWMF 015-018)"
ARDS = "ARDSNet (NEJM 2000); S3-Leitlinie Invasive Beatmung (DGAI, AWMF 001-021); DIVI-Empfehlungen Intensivtransport"
BUCCO = "Fachinformation Buccolam (Midazolam buccal); " + DGN_SE
PHYS = "Schmidt/Lang/Heckmann, Physiologie des Menschen; " + MARINO
X = ['Experte']

Q = [
# ===================== Standard-Fälle =====================
case('KAR-C3', 'KAR', 'Hypertensives Lungenödem',
     '76-jährige Frau, nachts plötzlich Luftnot, sitzt am Bettrand, brodelnde Atmung, schaumiges Sputum.',
     dict(HF=118, RR='218/112', SpO2=82, AF=34, GCS=15),
     [N('a', 'Auskultation: feuchte Rasselgeräusche bis über die Schulterblätter.', 'Was hat jetzt Priorität?', [
         ('Oberkörper hoch, Beine tief, O₂ und frühe CPAP/NIV', 1, 'Senkt Vor- und Nachlast und rekrutiert Alveolen.'),
         ('Flach lagern und Volumenbolus 500 ml', 0, 'Verschlechtert die Stauung.'),
         ('Sofortige Narkoseeinleitung und Intubation', 0, 'Bei wacher, kooperativer Patientin zuerst NIV.')]),
      N('b', 'Unter CPAP SpO₂ 90 %, RR weiter 210/110.', 'Welche medikamentöse Therapie passt am besten?', [
         ('Glyceroltrinitrat s.l. wiederholt (Nachlast-/Vorlastsenkung), dann Furosemid', 1, 'Hypertensives Lungenödem: rasche Nitrat-Gabe.'),
         ('Metoprolol i.v. zur Frequenzsenkung', 0, 'Negativ inotrop im akuten Lungenödem.'),
         ('Morphin 10 mg als Basistherapie', 0, 'Nicht routinemäßig.')], vit=dict(SpO2=90, RR='210/110')),
      N('c', 'Nach 20 min RR 165/95, SpO₂ 95 %.', 'Wie bewerten Sie die RR-Senkung?', [
         ('Angemessen – beim hypertensiven Lungenödem ist eine rasche Senkung erwünscht', 1, 'Ausnahme von der 25-%-Regel.'),
         ('Zu stark – nie mehr als 10 % senken', 0, 'Gilt nicht für das Lungenödem.'),
         ('Zu wenig – Ziel ist 110/70 binnen 10 min', 0, 'Zu aggressiv.')], vit=dict(RR='165/95', SpO2=95, HF=98, AF=24)),
      END('Übergabe auf die Intensivstation unter NIV; Echo: diastolische Dysfunktion.', dict(HF=92, RR='150/85', SpO2=96, AF=20))],
     NUN + '; ' + NIV + '; ' + ESC_AORTA, lvl=2),

case('AW-C3', 'AW', 'Wespenstich am Badesee',
     '28-jähriger Mann, vor 10 min von einer Wespe gestochen, generalisierte Urtikaria, Heiserkeit, Schwindel.',
     dict(HF=128, RR='80/45', SpO2=92, AF=26, GCS=15),
     [N('a', 'Inspiratorischer Stridor, Kreislauf instabil.', 'Erstes Medikament?', [
         ('Adrenalin 0,5 mg i.m. in den lateralen Oberschenkel', 1, 'Erste Wahl, ohne Zugang möglich.'),
         ('Dimetinden 8 mg i.v.', 0, 'Ergänzung, nicht Erstlinie.'),
         ('Prednisolon 250 mg i.v.', 0, 'Wirkt verzögert.')]),
      N('b', 'Nach 5 min RR 85/50, Stridor unverändert.', 'Nächster Schritt?', [
         ('Adrenalin i.m. wiederholen, Volumen 500–1000 ml, Adrenalin vernebeln', 1, 'Wiederholung nach 5–10 min.'),
         ('Abwarten, die Wirkung kommt verzögert', 0, 'Keine Zeit verlieren.'),
         ('Sofort Koniotomie', 0, 'Noch oxygenierbar.')], vit=dict(RR='85/50')),
      N('c', 'Besserung: RR 115/70, Stridor rückläufig. Der Patient möchte nach Hause.', 'Wie verfahren Sie?', [
         ('Transport und mehrstündige Überwachung (biphasische Reaktion); Notfallset/Allergologie organisieren', 1, 'Standard nach schwerer Anaphylaxie.'),
         ('Entlassung vor Ort, da symptomfrei', 0, 'Biphasische Reaktionen möglich.'),
         ('Nur Hausarzt morgen', 0, 'Zu spät.')], vit=dict(HF=104, RR='115/70', SpO2=97, AF=18)),
      END('Stationäre Überwachung, Adrenalin-Autoinjektor verordnet.', dict(HF=88, RR='120/75', SpO2=98))],
     ANA, lvl=2),

case('NEU-C3', 'NEU', 'Treppensturz unter Antikoagulation',
     '82-Jähriger unter Apixaban, Sturz von 4 Stufen, Kopfplatzwunde, initial GCS 14.',
     dict(HF=88, RR='165/90', SpO2=95, AF=16, GCS=14),
     [N('a', 'Während der Versorgung wird er zunehmend somnolent (GCS 11), rechte Pupille etwas weiter.', 'Was bedeutet das?', [
         ('Verdacht auf intrakranielle Blutung mit Raumforderung – zügiger Transport in ein Zentrum mit Neurochirurgie', 1, 'Antikoagulation + Vigilanzabfall = Notfall.'),
         ('Typische Commotio – Beobachtung zu Hause', 0, 'Unter Antikoagulation hochgefährlich.'),
         ('Hypoglykämie ausgeschlossen, daher kein Handlungsbedarf', 0, 'BZ messen ja, aber Blutung bleibt wahrscheinlich.')], vit=dict(GCS=11)),
      N('b', 'Voranmeldung erfolgt.', 'Welche Information ist für die Klinik besonders wichtig?', [
         ('Präparat und Zeitpunkt der letzten Einnahme (für Antagonisierung, z. B. Andexanet/PPSB)', 1, 'Steuert die Gerinnungstherapie.'),
         ('Hausarzt-Telefonnummer', 0, 'Nachrangig.'),
         ('Impfstatus', 0, 'Nicht vorrangig.')]),
      N('c', 'GCS fällt auf 8, schnarchende Atmung, RR 175/95.', 'Atemweg und Blutdruck?', [
         ('Atemwegssicherung mit kreislaufstabiler Einleitung, Normoventilation, Hypotonie unbedingt vermeiden', 1, 'Sekundärschäden verhindern.'),
         ('Hyperventilieren auf etCO₂ 25 mmHg', 0, 'Nur kurzfristig bei Einklemmung.'),
         ('RR rasch auf 110 systolisch senken', 0, 'Gefährdet die Hirnperfusion.')], vit=dict(GCS=8, RR='175/95')),
      END('CT: akutes Subduralhämatom, Entlastung nach Gerinnungsoptimierung.', dict(HF=80, RR='150/85', SpO2=99, GCS=3))],
     S3PT + '; ' + ROSSAINT, lvl=2),

case('TRA-C3', 'TRA', 'Messerstich in den Thorax',
     '24-Jähriger, Stichverletzung links parasternal, 4. ICR, unruhig, blass.',
     dict(HF=132, RR='82/55', SpO2=91, AF=30, GCS=14),
     [N('a', 'Kleine Wunde, keine starke äußere Blutung, gestaute Halsvenen.', 'Woran denken Sie?', [
         ('Perikardtamponade oder Spannungspneumothorax', 1, 'Obstruktiver Schock bei gestauten Halsvenen.'),
         ('Reiner Volumenmangel', 0, 'Halsvenen wären flach.'),
         ('Panikattacke', 0, '—')]),
      N('b', 'Atemgeräusch beidseits vorhanden, Herztöne leise.', 'Taktik?', [
         ('Scoop and run in das nächste Traumazentrum mit Thoraxchirurgie, Voranmeldung, permissive Hypotension', 1, 'Definitive Therapie ist chirurgisch.'),
         ('Ausgiebige Stabilisierung vor Ort mit 3 l Volumen', 0, 'Zeitverlust, Gerinnung verschlechtert.'),
         ('Messer/Wunde explorieren', 0, 'Nicht präklinisch.')]),
      N('c', 'Im RTW Kreislaufstillstand (PEA).', 'Maßnahme?', [
         ('Reversible Ursache behandeln: Entlastung der Tamponade (Klinik: Notfallthorakotomie), parallel CPR', 1, 'Traumatischer Arrest: Ursache vor Kompressionen.'),
         ('Nur Standard-ALS mit Adrenalin', 0, 'Hilft bei Tamponade kaum.'),
         ('Reanimation sofort beenden', 0, 'Penetrierendes Trauma hat die beste Prognose im traumatischen Arrest.')], vit=dict(HF='–', RR='–', SpO2='–', rhy='PEA')),
      END('Ankunft im Schockraum unter CPR, Notfallthorakotomie, Perikardentlastung, ROSC.', dict(rhy='Sinustachykardie', HF=140, RR='85/50'))],
     S3PT + '; ' + ERC_SPEC, lvl=2),

case('TRA-C4', 'TRA', 'Wohnungsbrand – Verbrennung mit Inhalationstrauma',
     '45-jähriger Mann, 80 kg, aus brennender Küche gerettet, Verbrennungen Gesicht, beide Arme, Rumpfvorderseite (Grad 2–3).',
     dict(HF=124, RR='130/80', SpO2=94, AF=28, GCS=14),
     [N('a', 'Rußspuren im Mund, versengte Nasenhaare, zunehmende Heiserkeit.', 'Atemweg?', [
         ('Frühe Intubation durch Erfahrenen erwägen (zunehmende Schwellung), großer Tubus', 1, 'Später ggf. unmöglich.'),
         ('Abwarten bis zur Klinik', 0, 'Ödem nimmt rasch zu.'),
         ('Larynxtubus als Plan A', 0, 'Supraglottische Schwellung.')]),
      N('b', 'VKOF-Schätzung: Kopf 9 %, beide Arme 18 %, Rumpf vorn 18 %.', 'Präklinische Infusionsrate (ABLS) für diesen Erwachsenen?', [
         ('ca. 500 ml/h balancierte Kristalloide', 1, 'ABLS-Startrate ≥ 14 Jahre.'),
         ('Parkland-Volumen der ersten 8 h in 30 min', 0, 'Massive Überinfusion.'),
         ('Keine Infusion, da kein Blutverlust', 0, 'Verbrennungsschock entsteht durch Kapillarleck.')]),
      N('c', 'Wassertemperatur der Kühlung wird diskutiert.', 'Wärmemanagement?', [
         ('Keine großflächige Kühlung, aktiv wärmen, steril abdecken', 1, 'Hypothermie verschlechtert die Prognose.'),
         ('20 min kaltes Wasser über alle Flächen', 0, 'Hypothermie.'),
         ('Brandsalbe auftragen', 0, 'Erschwert die Beurteilung.')]),
      END('Intubiert und in ein Brandverletztenzentrum transportiert (VKOF 45 %).', dict(HF=110, RR='120/75', SpO2=98, AF='beatmet', GCS=3))],
     BURN + '; ' + S3PT, lvl=2),

case('PAE-C3', 'PAE', 'Krampfendes Kleinkind',
     '3-jähriges Mädchen, 15 kg, Fieber 39,8 °C, krampft seit 7 min generalisiert, Eltern aufgelöst.',
     dict(HF=168, RR='–', SpO2=89, AF='unregelmäßig', GCS=3, T='39,8 °C'),
     [N('a', 'Kein Zugang.', 'Medikation?', [
         ('Midazolam buccal 5 mg (Altersstufe 1–5 Jahre)', 1, 'Buccolam: 3–12 Mon. 2,5 mg, 1–5 J. 5 mg, 5–10 J. 7,5 mg, 10–18 J. 10 mg.'),
         ('Diazepam rektal 30 mg', 0, 'Überdosis (übliche Dosis 5–10 mg).'),
         ('Abwarten bis 15 min', 0, 'Ab 5 min durchbrechen.')]),
      N('b', 'Krampf sistiert nach 3 min. Das Kind ist somnolent, atmet regelmäßig.', 'Was ist jetzt wichtig?', [
         ('Seitenlage, O₂, BZ messen, Atmung überwachen, Ursache (Infekt, Meningitis-Zeichen) beachten', 1, 'Postiktale Phase sichern.'),
         ('Sofort intubieren', 0, 'Nicht nötig bei suffizienter Atmung.'),
         ('Kaltes Bad zur Fiebersenkung', 0, 'Nicht indiziert.')], vit=dict(SpO2=95, AF=26, GCS=10, HF=150)),
      N('c', 'Die Eltern fragen, ob es ein „harmloser Fieberkrampf“ war.', 'Ihre Einschätzung?', [
         ('Mit 10 min Dauer und Behandlungsbedarf kompliziert – stationäre Abklärung', 1, 'Einfacher Fieberkrampf < 15 min, aber behandlungsbedürftiger Status sollte abgeklärt werden.'),
         ('Immer harmlos, Transport unnötig', 0, 'Meningitis/Status ausschließen.'),
         ('Sicher Epilepsie', 0, 'Nicht zu entscheiden.')]),
      END('In der Kinderklinik: Otitis media, unauffälliger Verlauf.', dict(HF=130, SpO2=98, GCS=15, T='38,6 °C'))],
     BUCCO + '; ' + ROSSAINT, lvl=2),

case('PAE-C4', 'PAE', 'Pseudokrupp um 3 Uhr nachts',
     '2-jähriger Junge, 12 kg, bellender Husten, inspiratorischer Stridor in Ruhe, Einziehungen.',
     dict(HF=150, RR='–', SpO2=93, AF=40, GCS=15),
     [N('a', 'Das Kind sitzt auf dem Schoß der Mutter und weint.', 'Erstes Vorgehen?', [
         ('Beruhigen, auf dem Schoß lassen, kühle Luft/O₂ vorhalten, keine Racheninspektion', 1, 'Aufregung verschlechtert den Stridor.'),
         ('Mundraum mit Spatel inspizieren', 0, 'Bei Epiglottitis gefährlich.'),
         ('Kind hinlegen und von der Mutter trennen', 0, '—')]),
      N('b', 'Stridor in Ruhe bleibt.', 'Medikamente?', [
         ('Kortikosteroid (z. B. Prednison rektal 100 mg oder Dexamethason 0,15 mg/kg) und Adrenalin vernebelt', 1, 'Standard beim schweren Krupp.'),
         ('Antibiotikum', 0, 'Viral.'),
         ('Salbutamol', 0, 'Kein Bronchospasmus.')]),
      N('c', 'Nach Adrenalin-Inhalation deutliche Besserung.', 'Wie weiter?', [
         ('Transport in die Kinderklinik zur Überwachung (Rebound nach 2–4 h möglich)', 1, 'Kurze Wirkdauer.'),
         ('Zu Hause lassen, da gebessert', 0, 'Rebound.'),
         ('Zweite Adrenalin-Dosis prophylaktisch', 0, 'Nur bei erneuter Verschlechterung.')], vit=dict(SpO2=97, AF=30, HF=140)),
      END('Stationäre Nacht, unauffällig.', dict(SpO2=98, AF=26))],
     ROSSAINT + '; ' + NFG, lvl=2),

case('TOX-C3', 'TOX', 'Pflanzenschutzmittel auf dem Hof',
     'Landwirt, 55 Jahre, nach Umfüllen eines Pflanzenschutzmittels: Speichelfluss, Erbrechen, Muskelzucken, Atemnot.',
     dict(HF=44, RR='100/60', SpO2=86, AF=28, GCS=13),
     [N('a', 'Kleidung durchnässt, chemischer Geruch.', 'Erste Maßnahme?', [
         ('Eigenschutz (Handschuhe/Schutzkleidung), Kleidung entfernen, Haut abspülen, frische Luft', 1, 'Organophosphate werden perkutan aufgenommen.'),
         ('Sofort Mund-zu-Mund-Beatmung', 0, 'Eigengefährdung.'),
         ('Zuerst Giftnotruf und abwarten', 0, 'Dekontamination und Therapie parallel.')]),
      N('b', 'Miosis, Bronchorrhö, Bradykardie.', 'Antidottherapie?', [
         ('Atropin 2–5 mg i.v., alle 5 min verdoppeln bis Bronchialsekretion sistiert; Obidoxim früh', 1, 'Ziel „trockene Lunge“.'),
         ('Atropin 0,5 mg einmalig', 0, 'Viel zu niedrig.'),
         ('Naloxon', 0, 'Kein Opioid.')]),
      N('c', 'Respiratorische Erschöpfung, Intubation geplant.', 'Welches Relaxans meiden Sie?', [
         ('Succinylcholin (verlängerte Wirkung bei gehemmter Cholinesterase)', 1, 'Rocuronium bevorzugen.'),
         ('Rocuronium', 0, 'Geeignet (ggf. höhere Dosis).'),
         ('Keins – beide gleich geeignet', 0, '—')], vit=dict(SpO2=84, AF=10, GCS=9)),
      END('Intubiert, Atropin kumulativ 48 mg, Intensivstation.', dict(HF=96, RR='115/70', SpO2=96, AF='beatmet', GCS=3))],
     GIZ + '; ' + FWDV500, lvl=2),

case('TOX-C4', 'TOX', 'Gestürzt im Garten – unterkühlt',
     '84-jährige Frau liegt nach Sturz seit der Nacht im Garten (4 °C), kalt, verlangsamt.',
     dict(HF=42, RR='95/55', SpO2='–', AF=8, GCS=10, T='29 °C'),
     [N('a', 'Kein Kältezittern, Bewusstsein getrübt.', 'Stadium und Handling?', [
         ('Mittelgradige Hypothermie – horizontal und schonend bewegen, Wärmeerhalt', 1, 'Grobe Manipulation kann Kammerflimmern auslösen.'),
         ('Leichte Hypothermie – aufsetzen und warme Getränke', 0, 'Nicht bei Bewusstseinstrübung.'),
         ('Sofort Extremitäten aktiv massieren', 0, 'Afterdrop-/Arrhythmiegefahr.')]),
      N('b', 'Beim Umlagern Kammerflimmern.', 'Vorgehen bei 29 °C?', [
         ('CPR, bis zu 3 Schocks, kein Adrenalin bis > 30 °C, Transport in ECLS-Zentrum', 1, 'ERC: Hypothermie-Arrest.'),
         ('Adrenalin alle 3–5 min wie üblich', 0, 'Unter 30 °C zurückhalten.'),
         ('Reanimation beenden – Prognose infaust', 0, 'Hypothermie schützt das Gehirn.')], vit=dict(rhy='VF', HF='–', RR='–')),
      N('c', 'Transport unter mechanischer Reanimation.', 'Zielklinik?', [
         ('Zentrum mit ECLS/Herz-Lungen-Maschine, Voranmeldung', 1, 'Wiedererwärmung extrakorporal.'),
         ('Nächstes Krankenhaus ohne ECLS', 0, 'Nur wenn ECLS unerreichbar.'),
         ('Zurück ins Haus zum Aufwärmen', 0, '—')]),
      END('An der ECLS wiedererwärmt, ROSC bei 32 °C.', dict(rhy='Sinusrhythmus', HF=70, RR='100/60', T='33 °C'))],
     ERC_SPEC, lvl=2),

case('KAR-C4', 'KAR', 'Herzrasen in der 30. SSW',
     '31-jährige Schwangere (30. SSW), plötzlich Herzrasen, Schwindel, RR stabil.',
     dict(rhy='Schmalkomplextachykardie', HF=192, RR='112/70', SpO2=98, AF=20, GCS=15),
     [N('a', 'Regelmäßige Schmalkomplextachykardie ohne sichtbare P-Wellen.', 'Erster Therapieschritt?', [
         ('Modifiziertes Valsalva-Manöver (Pressen, dann Rückenlage mit Beinhochlagerung)', 1, 'Erstlinie auch in der Schwangerschaft.'),
         ('Sofortige Kardioversion ohne Sedierung', 0, 'Patientin ist stabil.'),
         ('Amiodaron 300 mg', 0, 'In der Schwangerschaft zu meiden.')]),
      N('b', 'Kein Erfolg. Die Patientin liegt flach auf dem Rücken, ihr wird übel.', 'Was beachten Sie?', [
         ('Linksseitenlage bzw. Uterus nach links verlagern (V.-cava-Kompression)', 1, 'Ab ca. 20. SSW.'),
         ('Rückenlage beibehalten', 0, 'Hypotonie durch aortokavale Kompression.'),
         ('Beine tief lagern', 0, '—')]),
      N('c', 'Weiter stabil.', 'Medikamentöse Option?', [
         ('Adenosin 6 mg schnell i.v., ggf. 12 mg – gilt in der Schwangerschaft als sicher', 1, 'Sehr kurze Halbwertszeit.'),
         ('Verapamil als Erstwahl vor Adenosin', 0, 'Zweitlinie.'),
         ('Abwarten bis zur Entbindung', 0, '—')]),
      END('Nach Adenosin 12 mg Sinusrhythmus; Übergabe in die Kardiologie mit geburtshilflicher Mitbetreuung.', dict(rhy='Sinusrhythmus', HF=88, RR='118/72'))],
     ERC_TACHY + '; ' + ERC_SPEC, lvl=2),

case('TAK-C3', 'TAK', 'Aggressiver Patient mit Kopfplatzwunde',
     'Nachts vor einer Kneipe: Mann, ca. 35, stark alkoholisiert, blutende Kopfplatzwunde, beschimpft das Team und schubst den NotSan.',
     dict(HF=104, RR='150/90', SpO2=97, AF=18, GCS=14),
     [N('a', '—', 'Was tun Sie zuerst?', [
         ('Abstand, Rückzug zum Fahrzeug, Polizei nachfordern, Fluchtweg sichern', 1, 'Eigenschutz geht vor.'),
         ('Patienten festhalten und versorgen', 0, 'Eskalationsgefahr.'),
         ('Einsatz abbrechen und wegfahren ohne Meldung', 0, 'Dokumentation und Meldung nötig.')]),
      N('b', 'Mit Polizei vor Ort lässt er sich untersuchen. Er lehnt den Transport ab, wiederholt dieselben Fragen, ist zeitlich nicht orientiert.', 'Einwilligungsfähigkeit?', [
         ('Fraglich – Alkohol und mögliches SHT können die Einwilligungsfähigkeit aufheben; bei Gefahr Transport nach Notstandsrecht/Landesrecht erwägen', 1, 'Sorgfältig prüfen und dokumentieren.'),
         ('Jeder Wache ist einwilligungsfähig', 0, 'Wachheit ≠ Einwilligungsfähigkeit.'),
         ('Alkohol schließt eine Hirnverletzung aus', 0, 'Maskiert eher.')]),
      N('c', 'Er wird schläfriger, GCS 12.', 'Konsequenz?', [
         ('Transport in eine Klinik mit CT/Neurochirurgie unter Polizeibegleitung, engmaschige Überwachung', 1, 'Vigilanzabfall nicht dem Alkohol zuschreiben.'),
         ('Ausnüchterung in Polizeigewahrsam', 0, 'Gefährlich bei möglichem SHT.'),
         ('Abwarten vor Ort', 0, '—')], vit=dict(GCS=12)),
      END('CT: epidurales Hämatom, Notfall-OP. Einsatz und Übergriff dokumentiert und gemeldet.', dict(GCS=12))],
     STGB + '; ' + BGB + '; ' + S3PT, lvl=2),

case('MANV-C3', 'MANV', 'Brand im Pflegeheim',
     'Nachtalarm: Brand im Pflegeheim, 14 Bewohner von der Feuerwehr evakuiert, viele mit Rauchgasexposition. Sie sind der erste Notarzt.',
     dict(HF='–', RR='–', SpO2='–', AF='–', GCS='–'),
     [N('a', '—', 'Ihre erste Aufgabe?', [
         ('Mit dem Einsatzleiter Feuerwehr Lage klären, Patientenablage festlegen, Lagemeldung und Nachforderung', 1, 'Führung bis LNA/OrgL.'),
         ('Den ersten Bewohner intubieren', 0, 'Individualversorgung bindet Sie.'),
         ('Selbst ins Gebäude gehen', 0, 'Gefahrenbereich – Feuerwehr.')]),
      N('b', 'Mehrere Bewohner sind verwirrt; Pulsoxymeter zeigen 98–99 %.', 'Wie beurteilen Sie die Sättigung?', [
         ('Unzuverlässig bei CO – SpCO messen bzw. großzügig 100 % O₂', 1, 'Standard-Pulsoxymetrie misst CO-Hb als O₂-Hb.'),
         ('Normal – keine O₂-Therapie nötig', 0, 'Trugschluss.'),
         ('Verwirrtheit ist bei Pflegeheimbewohnern normal', 0, 'Neu aufgetretene Verwirrtheit ist Warnsignal.')]),
      N('c', 'Eine Bewohnerin ist bewusstlos, Laktat (POCT) 12 mmol/l, RR 70/40.', 'Priorität und Therapie?', [
         ('SK I, Verdacht auf Cyanidintoxikation – Hydroxocobalamin 5 g, Atemwegssicherung', 1, 'Brandrauch + Laktat ↑ + Schock.'),
         ('SK III, später versorgen', 0, 'Vital bedroht.'),
         ('Natriumthiosulfat als einzige Therapie ohne O₂', 0, 'O₂ immer; Hydroxocobalamin bevorzugt.')]),
      END('LNA übernimmt; 3 Patienten SK I, 5 SK II, 6 SK III auf vier Kliniken verteilt.')],
     MANVLIT + '; ' + GIZ + '; ' + SK, lvl=2),

# ===================== Experten-Fälle =====================
case('TOX-X1', 'TOX', 'Experte: Frostschutzmittel in der Garage',
     'Somnolenter 48-Jähriger in seiner Garage, neben ihm ein offener Kanister Kühlerfrostschutz. Ihr NEF führt ein POCT-BGA-Gerät. Werte: pH 7,12; PaCO₂ 22 mmHg; HCO₃⁻ 7 mmol/l; Na⁺ 140; Cl⁻ 104 mmol/l; Glukose 90 mg/dl; Harnstoff 30 mg/dl; Laktat 2,0 mmol/l; gemessene Osmolalität 330 mOsm/kg.',
     dict(HF=112, RR='135/80', SpO2=97, AF=32, GCS=12),
     [N('a', 'Kussmaul-Atmung.', 'Wie hoch ist die Anionenlücke (ohne K⁺)?', [
         ('29 mmol/l – erhöht', 1, '140 − (104 + 7) = 29.'),
         ('19 mmol/l – grenzwertig', 0, 'Rechenfehler.'),
         ('36 mmol/l – nur durch Laktat erklärbar', 0, 'Laktat ist nur 2,0 mmol/l.')]),
      N('b', '—', 'Ist die respiratorische Kompensation adäquat (Winter-Formel)?', [
         ('Nein – erwartet sind 1,5 × 7 + 8 = 18,5 ± 2 mmHg; 22 mmHg sprechen für eine zusätzliche respiratorische Azidose (Erschöpfung)', 1, 'Warnzeichen für drohende Dekompensation.'),
         ('Ja – 22 mmHg sind adäquat', 0, 'Oberhalb des Erwartungsbereichs.'),
         ('Es liegt eine respiratorische Alkalose vor', 0, 'pH 7,12.')]),
      N('c', '—', 'Berechnete Osmolalität (2 × Na⁺ + Glukose/18 + Harnstoff/6) und osmotische Lücke?', [
         ('290 mOsm/kg berechnet – Lücke ≈ 40: hochverdächtig auf toxischen Alkohol', 1, '280 + 5 + 5 = 290; 330 − 290 = 40.'),
         ('330 berechnet – Lücke 0', 0, 'Rechenfehler.'),
         ('Ohne Ethanolspiegel nicht interpretierbar', 0, 'Ethanol erhöht die Lücke ebenfalls, ist hier aber nicht angegeben – die Lücke ist dennoch verdächtig.')]),
      N('d', 'Verdacht: Ethylenglykol.', 'Spezifische Therapie?', [
         ('Fomepizol (alternativ Ethanol) zur Hemmung der Alkoholdehydrogenase, frühe Hämodialyse, GIZ einbeziehen', 1, 'Verhindert Bildung toxischer Metabolite (Glykolat, Oxalat).'),
         ('Natriumbicarbonat allein genügt', 0, 'Nur supportiv.'),
         ('Forcierte Diurese mit Furosemid', 0, 'Nicht wirksam, Nierenschaden droht.')]),
      N('e', 'GCS fällt auf 8, Intubation wird nötig.', 'Beatmungsstrategie nach Intubation?', [
         ('Hohes Atemminutenvolumen, um die kompensatorische Hyperventilation fortzuführen – sonst pH-Absturz', 1, 'Normoventilation wäre hier gefährlich.'),
         ('Normoventilation mit PaCO₂ 40 mmHg', 0, 'pH fiele drastisch.'),
         ('Permissive Hyperkapnie', 0, 'Verschärft die Azidose.')], vit=dict(GCS=8)),
      END('Fomepizol und Dialyse, Oxalatkristalle im Urin bestätigen Ethylenglykol.', dict(HF=98, RR='125/75', SpO2=99, AF='beatmet', GCS=3))],
     GIZ + '; ' + PHYS, lvl=3, tags=X),

case('TOX-X2', 'TOX', 'Experte: Trizyklika-Intoxikation',
     '34-jährige Frau, neben ihr leere Packungen Amitriptylin. GCS 9, trockene, warme Haut, Mydriasis. 12-Kanal-EKG: Sinustachykardie, QRS 150 ms, R in aVR 4 mm.',
     dict(rhy='Breitkomplex-Sinustachykardie', HF=134, RR='84/50', SpO2=93, AF=14, GCS=9),
     [N('a', '—', 'Wichtigste sofortige Pharmakotherapie?', [
         ('Natriumbicarbonat 8,4 % 1–2 mmol/kg als Bolus', 1, 'Natriumlast und Alkalisierung antagonisieren die Natriumkanalblockade.'),
         ('Amiodaron 300 mg wegen Breitkomplex', 0, 'Verstärkt Kardiotoxizität.'),
         ('Flumazenil', 0, 'Krampfauslösend.')]),
      N('b', '—', 'Therapieziel der Bicarbonat-Therapie?', [
         ('pH 7,45–7,55 und QRS-Verschmälerung', 1, 'Übliches Zielfenster.'),
         ('pH 7,35', 0, 'Zu niedrig.'),
         ('pH > 7,65', 0, 'Gefahr schwerer Alkalose/Hypokaliämie.')]),
      N('c', 'Generalisierter Krampfanfall.', 'Antikonvulsive Therapie?', [
         ('Benzodiazepin; Phenytoin vermeiden (Natriumkanalblocker)', 1, 'Phenytoin kann die Kardiotoxizität verstärken.'),
         ('Phenytoin 20 mg/kg', 0, 'Kontraproduktiv.'),
         ('Physostigmin als Routinetherapie', 0, 'Bei TCA kontraindiziert (Asystoliegefahr).')]),
      N('d', 'Intubation wird nötig.', 'Was beachten Sie?', [
         ('Vor Einleitung Bicarbonat, Apnoezeit minimieren, danach leichte Hyperventilation zur Alkalisierung', 1, 'Azidose während der Apnoe verschärft die Toxizität.'),
         ('Hypoventilation auf PaCO₂ 50 mmHg', 0, 'Azidose ↑.'),
         ('Keine Besonderheiten', 0, '—')]),
      N('e', 'Trotz Bicarbonat RR 70/40.', 'Kreislauftherapie?', [
         ('Noradrenalin (α-Wirkung); Lipidemulsion als Rescue erwägen', 1, 'TCA blockieren α-Rezeptoren.'),
         ('Dobutamin', 0, 'Vasodilatation.'),
         ('Esmolol', 0, 'Negativ inotrop.')], vit=dict(RR='70/40')),
      END('QRS 108 ms nach 3 Boli, Noradrenalin, Intensivstation.', dict(rhy='Sinustachykardie', HF=110, RR='100/60', SpO2=98, AF='beatmet', GCS=3))],
     GIZ + '; ' + ERC_SPEC + '; ' + MARINO, lvl=3, tags=X),

case('PHA-X1', 'PHA', 'Experte: Lokalanästhetika-Intoxikation in der Praxis',
     'Handchirurgische Praxis: 80-kg-Patient erhielt eine axilläre Plexusanästhesie mit 40 ml Ropivacain 0,75 % (300 mg). Kurz darauf metallischer Geschmack, Krampfanfall.',
     dict(HF=52, RR='90/50', SpO2=88, AF='unregelmäßig', GCS=3),
     [N('a', '—', 'Erste Maßnahmen?', [
         ('Injektion beenden, Hilfe holen, Atemweg sichern, 100 % O₂, Krampf mit Benzodiazepin durchbrechen', 1, 'Hypoxie und Azidose steigern die Toxizität.'),
         ('Abwarten – der Krampf limitiert sich selbst', 0, 'Azidose/Hypoxie verschlechtern die Kardiotoxizität.'),
         ('Hochdosiert Propofol trotz Hypotonie', 0, 'Kreislaufdepression – nur kleine Dosen.')]),
      N('b', 'Bradykardie 40/min, RR 70/40.', 'Lipidtherapie (20 %) bei 80 kg?', [
         ('Bolus 1,5 ml/kg (120 ml) über 1 min, dann 15 ml/kg/h', 1, 'AAGBI-Schema.'),
         ('Bolus 0,15 ml/kg', 0, 'Zehnfach zu niedrig.'),
         ('Propofol 1 % als Lipidersatz', 0, 'Lipidgehalt viel zu gering.')], vit=dict(HF=40, RR='70/40')),
      N('c', 'Kreislaufstillstand (Asystolie).', 'Besonderheiten der Reanimation?', [
         ('Adrenalin in reduzierten Dosen (≤ 1 µg/kg), Lipid-Bolus bis 2× wiederholen, lange reanimieren, ECLS erwägen', 1, 'LA-induzierter Stillstand kann prolongierte CPR erfordern.'),
         ('Lidocain als Antiarrhythmikum', 0, 'Weiteres Lokalanästhetikum.'),
         ('Standarddosis Adrenalin und Abbruch nach 20 min', 0, 'Zu früh.')], vit=dict(rhy='Asystolie', HF='–', RR='–')),
      N('d', '—', 'Kumulative Höchstdosis Lipidemulsion?', [
         ('ca. 12 ml/kg', 1, 'Obergrenze nach AAGBI.'),
         ('ca. 50 ml/kg', 0, 'Überdosierung (Fettembolie, Pankreatitis).'),
         ('Keine Obergrenze', 0, '—')]),
      END('ROSC nach 35 min CPR und 3 Lipid-Boli; Intensivstation, Pankreatitis-Monitoring.', dict(rhy='Sinusrhythmus', HF=88, RR='105/60', SpO2=97))],
     LAST, lvl=3, tags=X),

case('AW-X1', 'AW', 'Experte: ARDS-Intensivverlegung',
     'Verlegung eines beatmeten Mannes (178 cm, 105 kg) mit schwerem ARDS in ein ARDS-Zentrum, Fahrzeit 90 min. Aktuell: VT 650 ml, PEEP 12, Pplat 31 cmH₂O, FiO₂ 0,8, AMV 9 l/min.',
     dict(HF=104, RR='110/65', SpO2=90, AF='beatmet', GCS=3, etCO2=52),
     [N('a', '—', 'Welches Tidalvolumen entspricht 6 ml/kg Idealgewicht (ARDSNet: 50 + 0,91 × [Größe − 152,4])?', [
         ('ca. 440 ml', 1, 'PBW = 50 + 0,91 × 25,6 ≈ 73 kg → 6 × 73 ≈ 440 ml.'),
         ('ca. 630 ml', 0, '6 ml/kg tatsächliches Gewicht – falsch.'),
         ('ca. 300 ml', 0, 'Zu niedrig.')]),
      N('b', '—', 'Bewertung des Driving Pressure?', [
         ('ΔP = 31 − 12 = 19 cmH₂O – zu hoch (Ziel ≤ 15): VT reduzieren', 1, 'Driving Pressure korreliert mit Mortalität.'),
         ('ΔP = 43 cmH₂O', 0, 'Pplat minus PEEP.'),
         ('Unproblematisch, solange Pplat ≤ 35', 0, 'Ziel Pplat ≤ 30 und ΔP ≤ 15.')]),
      N('c', 'Transport-Respirator mischt Umgebungsluft zu.', 'Sauerstoffbedarf für 90 min (FiO₂ 0,8, AMV 9 l/min, ohne Antriebsgas)?', [
         ('≈ 600 l Verbrauch (9 × [0,8 − 0,21]/0,79 ≈ 6,7 l/min) – mit 100 % Reserve ≥ 1200 l mitführen', 1, 'Reserve für Verzögerungen.'),
         ('≈ 200 l', 0, 'Zu wenig.'),
         ('≈ 4000 l', 0, 'Unrealistisch.')]),
      N('d', 'Umlagerung auf den Transportrespirator.', 'Wie vermeiden Sie einen Derecruitment-Kollaps?', [
         ('Diskonnektionen vermeiden; ggf. Tubus kurz abklemmen bei Gerätewechsel, PEEP beibehalten', 1, 'PEEP-Verlust → Atelektase, Hypoxie.'),
         ('PEEP vor dem Transport auf 0 senken', 0, 'Massive Hypoxie.'),
         ('Während der Fahrt manuell mit Beutel beatmen', 0, 'Unkontrollierte Volumina/PEEP.')]),
      N('e', 'Unterwegs: SpO₂ 82 %, steigender Spitzendruck.', 'Systematische Ursachensuche?', [
         ('DOPES: Dislokation, Obstruktion, Pneumothorax, Equipment, Stacking (Auto-PEEP)', 1, 'Strukturiert vorgehen; ggf. kurz diskonnektieren.'),
         ('Sofort Relaxans ohne Diagnostik', 0, 'Ursache bleibt.'),
         ('FiO₂ senken', 0, '—')], vit=dict(SpO2=82)),
      END('Ursache: Sekretpfropf – abgesaugt, Ankunft mit SpO₂ 91 %, Übernahme an die ECMO-Bereitschaft.', dict(SpO2=91, etCO2=55))],
     ARDS, lvl=3, tags=X),

case('KAR-X1', 'KAR', 'Experte: Septischer Schock',
     '78-jährige Frau (78 kg) aus dem Pflegeheim, Urosepsis-Verdacht. Nach 1500 ml Kristalloid weiter RR 78/40, Laktat 5,0 mmol/l, Rekapillarisierung 5 s.',
     dict(HF=124, RR='78/40', SpO2=93, AF=28, GCS=13, T='39,1 °C'),
     [N('a', '—', 'Nächster Schritt?', [
         ('Noradrenalin, Ziel MAP ≥ 65 mmHg; weitere Volumengabe nur nach Reevaluation', 1, 'Früher Vasopressor.'),
         ('Weitere 3 l Kristalloid ohne Reevaluation', 0, 'Überinfusion.'),
         ('Dopamin als First-line', 0, 'Mehr Arrhythmien.')]),
      N('b', 'Noradrenalin 5 mg/50 ml (100 µg/ml).', 'Laufrate für 0,15 µg/kg/min?', [
         ('ca. 7 ml/h', 1, '0,15 × 78 = 11,7 µg/min = 702 µg/h → 7 ml/h.'),
         ('ca. 0,7 ml/h', 0, 'Faktor 10.'),
         ('ca. 70 ml/h', 0, 'Faktor 10.')]),
      N('c', '—', 'Antibiotikatherapie?', [
         ('Innerhalb von 1 h nach Schockerkennung; Blutkulturen vorher, sofern ohne Verzögerung', 1, 'SSC 2021.'),
         ('Erst nach Erregernachweis', 0, 'Lebensgefährliche Verzögerung.'),
         ('Innerhalb von 6 h genügt', 0, 'Beim Schock zu spät.')]),
      N('d', 'Nach 6 h Noradrenalin 0,4 µg/kg/min.', 'Ergänzung?', [
         ('Hydrocortison 200 mg/Tag (ab Noradrenalin ≥ 0,25 µg/kg/min über ≥ 4 h)', 1, 'SSC 2021; alternativ Vasopressin zusätzlich.'),
         ('Methylprednisolon 1 g', 0, 'Nicht indiziert.'),
         ('Noradrenalin stoppen, Dobutamin allein', 0, 'Vasoplegie bleibt.')], vit=dict(RR='88/48')),
      N('e', 'Laktat nach 2 h: 3,1 mmol/l, Rekapillarisierung 3 s.', 'Steuerung?', [
         ('Kapilläre Füllungszeit ist eine valide Steuergröße; Laktat-Trend zur Reevaluation nutzen', 1, 'ANDROMEDA-SHOCK.'),
         ('Volumen geben, bis Laktat normal ist', 0, 'Laktat ist nicht nur hypoxiebedingt.'),
         ('Laktat ist irrelevant', 0, '—')], vit=dict(RR='96/52', HF=108)),
      END('Fokus: Pyelonephritis mit Harnstau, Entlastung durch Urologie.', dict(HF=98, RR='108/58', SpO2=95))],
     SSC, lvl=3, tags=X),

case('TOX-X3', 'TOX', 'Experte: Hyperkaliämie im Periarrest',
     'Dialysepatient, 70 kg, Dialyse vor 4 Tagen verpasst. Schwach, HF 38/min, breite QRS-Komplexe. POCT-Kalium 8,1 mmol/l, pH 7,22.',
     dict(rhy='Breitkomplex-Bradykardie', HF=38, RR='82/45', SpO2=94, AF=20, GCS=14),
     [N('a', '—', 'Erste spezifische Maßnahme?', [
         ('Calcium i.v. zur Membranstabilisierung – CaCl₂ 10 % (10 ml) enthält etwa dreimal so viel Ca²⁺ wie Calciumgluconat 10 % (10 ml)', 1, 'Wirkt in Minuten, senkt Kalium aber nicht.'),
         ('Calcium senkt das Serumkalium direkt', 0, 'Nur Membranstabilisierung.'),
         ('Calcium ist bei Bradykardie kontraindiziert', 0, '—')]),
      N('b', '—', 'Maßnahmen zur Kaliumverschiebung nach intrazellulär?', [
         ('Insulin 10 IE + 25 g Glukose i.v.; Salbutamol 10–20 mg vernebelt', 1, 'ERC-Empfehlung.'),
         ('Insulin 1 IE', 0, 'Unwirksam.'),
         ('Furosemid als Hauptmaßnahme bei Anurie', 0, 'Kein Effekt bei Anurie.')]),
      N('c', 'Atemwegssicherung wird erwogen.', 'Relaxans?', [
         ('Rocuronium – kein Succinylcholin (K⁺-Anstieg ca. 0,5 mmol/l)', 1, 'Succinylcholin kontraindiziert.'),
         ('Succinylcholin ist unproblematisch', 0, '—'),
         ('Keine Relaxierung möglich', 0, '—')]),
      N('d', 'Bicarbonat soll zusätzlich gegeben werden.', 'Was beachten Sie?', [
         ('Nicht über denselben Zugang wie Calcium ohne Spülung (Ausfällung von Calciumcarbonat)', 1, 'Separate Zugänge bzw. gründlich spülen.'),
         ('Bicarbonat und Calcium in einer Spritze mischen', 0, 'Präzipitation.'),
         ('Bicarbonat senkt Kalium immer stärker als Insulin', 0, 'Schwächer.')]),
      N('e', 'Kalium sinkt auf 6,4 mmol/l, HF 68/min.', 'Definitive Therapie?', [
         ('Zeitnahe Dialyse – Shift-Maßnahmen wirken nur vorübergehend (Rebound nach Stunden)', 1, 'Elimination nötig.'),
         ('Keine weitere Maßnahme nötig', 0, 'Rebound.'),
         ('Nur Salbutamol fortführen', 0, '—')], vit=dict(rhy='Sinusrhythmus', HF=68, RR='110/60')),
      END('Notfalldialyse, Kalium 4,8 mmol/l.', dict(rhy='Sinusrhythmus', HF=74, RR='120/70', SpO2=97))],
     ERC_SPEC + '; ' + SMITH_K, lvl=3, tags=X),

case('PHA-X2', 'PHA', 'Experte: Maligne Hyperthermie im OP-Zentrum',
     'Notarzt-Einsatz in ein ambulantes OP-Zentrum: 85-kg-Patient, Narkose mit Sevofluran nach Succinylcholin. etCO₂ steigt trotz erhöhtem AMV auf 75 mmHg, Masseterspasmus, Temperatur 39 °C.',
     dict(HF=142, RR='150/85', SpO2=93, AF='beatmet', GCS=3, etCO2=75, T='39,0 °C'),
     [N('a', '—', 'Sofortmaßnahmen?', [
         ('Triggersubstanz stoppen (Verdampfer aus/entfernen), mit hohem Frischgasfluss 100 % O₂ hyperventilieren, Dantrolen anfordern', 1, 'Früher etCO₂-Anstieg ist ein Leitsymptom.'),
         ('Antipyretika und Narkose fortsetzen', 0, 'Unwirksam.'),
         ('Sevofluran erhöhen zur Muskelrelaxation', 0, 'Trigger.')]),
      N('b', '—', 'Dantrolen-Initialdosis (2,5 mg/kg) – wie viele Flaschen à 20 mg?', [
         ('ca. 210 mg = 11 Flaschen (je 60 ml Aqua)', 1, '2,5 × 85 = 212,5 mg. Hoher Personalaufwand beim Auflösen!'),
         ('ca. 21 mg = 1 Flasche', 0, 'Zehnfach zu niedrig.'),
         ('ca. 2100 mg', 0, 'Zehnfach zu hoch.')]),
      N('c', 'Nach 10 min etCO₂ weiter 65 mmHg.', 'Wie weiter?', [
         ('Dantrolen wiederholen bis Symptomkontrolle (kumulativ bis ca. 10 mg/kg, ggf. mehr)', 1, 'Titration nach etCO₂, HF, Temperatur.'),
         ('Kein weiteres Dantrolen, da Höchstdosis erreicht', 0, 'Bei 2,5 mg/kg noch nicht.'),
         ('Umstieg auf Propofol reicht', 0, 'Propofol ist triggerfrei, ersetzt aber kein Dantrolen.')]),
      N('d', 'Hyperkaliämie (6,8 mmol/l), ventrikuläre Extrasystolen.', 'Was meiden Sie?', [
         ('Calciumantagonisten (z. B. Verapamil) – mit Dantrolen Gefahr von Hyperkaliämie und Kardiodepression', 1, 'Hyperkaliämie mit Insulin-Glukose, Calcium behandeln.'),
         ('Insulin-Glukose', 0, 'Indiziert.'),
         ('Calcium bei EKG-Veränderungen', 0, 'Indiziert.')]),
      N('e', 'Stabilisierung.', 'Weitere Versorgung?', [
         ('Intensivstation mit Dantrolen-Vorrat, Kühlen, Rhabdomyolyse/Myoglobinurie überwachen, später MH-Abklärung', 1, 'Rezidivgefahr in den ersten 24 h.'),
         ('Entlassung nach Aufwachen', 0, '—'),
         ('Normalstation ohne Monitoring', 0, '—')], vit=dict(etCO2=45, HF=104, T='38,2 °C')),
      END('Intensivtherapie, CK-Maximum 48.000 U/l, Nieren unter Diurese stabil.', dict(HF=92, RR='125/70', SpO2=98, etCO2=40, T='37,4 °C'))],
     MH, lvl=3, tags=X),

case('PAE-X1', 'PAE', 'Experte: Eklampsie in der 36. SSW',
     '32-jährige Erstgebärende, 36. SSW, Kopfschmerz, Augenflimmern, dann generalisierter Krampfanfall. RR 178/116 mmHg.',
     dict(HF=112, RR='178/116', SpO2=90, AF=22, GCS=6),
     [N('a', 'Der Anfall sistiert nach 90 s.', 'Medikament der Wahl zur Anfallsprophylaxe/-therapie?', [
         ('Magnesiumsulfat 4–6 g i.v. über 15–20 min, dann Erhaltungsdosis', 1, 'Überlegen gegenüber Benzodiazepinen und Phenytoin.'),
         ('Diazepam 40 mg als Mittel der Wahl', 0, 'Atemdepression, unterlegen.'),
         ('Phenytoin', 0, 'Unterlegen.')]),
      N('b', '—', 'Blutdruckziel und Medikamente?', [
         ('Senkung auf < 160/110 mmHg, vorsichtig titriert (z. B. Urapidil i.v. oder Nifedipin p.o.)', 1, 'Zu starke Senkung gefährdet die uteroplazentare Perfusion.'),
         ('Rasche Senkung auf 110/70', 0, 'Fetale Hypoxie.'),
         ('Keine Senkung, um die Plazenta zu perfundieren', 0, 'Zerebrale Blutung droht.')]),
      N('c', 'Unter Magnesium wird die Patientin zunehmend schläfrig, Atemfrequenz 9/min.', 'Woran denken Sie und was hilft?', [
         ('Magnesium-Überdosierung – Patellarsehnenreflex prüfen (erlischt vor der Atemdepression), Infusion stoppen, Calciumgluconat 10 % 10 ml', 1, 'Antidot Calcium.'),
         ('Normale postiktale Phase – Magnesium erhöhen', 0, 'Gefährlich.'),
         ('Naloxon', 0, '—')], vit=dict(AF=9, GCS=11)),
      N('d', 'Oberbauchschmerz rechts, POCT: Thrombozyten 68/nl.', 'Einordnung und Transportziel?', [
         ('HELLP-Syndrom – Linksseitenlage, Transport in ein Perinatalzentrum Level 1 mit Voranmeldung; Entbindung ist kausale Therapie', 1, 'Gerinnung und Leber überwachen.'),
         ('Gastritis – Pantoprazol und nach Hause', 0, '—'),
         ('Nächstes Krankenhaus ohne Geburtshilfe', 0, '—')]),
      END('Notsectio im Perinatalzentrum; Mutter und Kind stabil.', dict(HF=96, RR='150/95', SpO2=97, AF=16, GCS=14))],
     HSE + '; ' + ROSSAINT, lvl=3, tags=X),
]
