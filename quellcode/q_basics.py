"""Basics: Anatomie & Physiologie (Grundlagen-Niveau)."""
from qlib import *

PHYS = "Schmidt/Lang/Heckmann, Physiologie des Menschen (Springer); Silbernagl/Despopoulos, Taschenatlas Physiologie"
ANAT = "Schünke/Schulte/Schumacher, Prometheus LernAtlas der Anatomie (Thieme)"
CROSS = "Cross & Plunkett, Physics, Pharmacology and Physiology for Anaesthetists; " + MARINO
T = 'BAS'

Q = [
mtf('BAS-01', T, 'Atemwegsanatomie', 'Anatomie der Atemwege – was trifft zu?', [
    ('Die Membrana cricothyroidea liegt zwischen Schild- und Ringknorpel und ist der Zugangsort der Koniotomie.', 1, 'Tastbar als Delle unterhalb des Schildknorpels.'),
    ('Der rechte Hauptbronchus ist kürzer und verläuft steiler als der linke – zu tief eingeführte Tuben gelangen daher meist nach rechts.', 1, 'Einseitige Intubation rechts ist typisch.'),
    ('Die Tubusspitze liegt beim Erwachsenen optimal ca. 2 cm unterhalb der Carina.', 0, 'Optimal ca. 2–4 cm oberhalb der Carina.'),
    ('Beim Macintosh-Spatel wird die Epiglottis direkt aufgeladen.', 0, 'Die Spatelspitze liegt in der Vallecula; der gerade Miller-Spatel lädt die Epiglottis direkt.'),
    ('Der N. laryngeus recurrens innerviert alle inneren Kehlkopfmuskeln außer dem M. cricothyroideus.', 1, 'Der M. cricothyroideus wird vom N. laryngeus superior versorgt.'),
], ANAT + '; ' + AWM, 1),

mtf('BAS-02', T, 'Herz & Erregungsleitung', 'Herzanatomie und Erregungsleitung:', [
    ('Der Sinusknoten liegt im rechten Vorhof an der Einmündung der V. cava superior.', 1, 'Primärer Schrittmacher, 60–80/min.'),
    ('Beim Rechtsversorgungstyp versorgt die rechte Koronararterie meist auch den AV-Knoten.', 1, 'Daher AV-Blockierungen beim Hinterwandinfarkt.'),
    ('Die Eigenfrequenz der Purkinje-Fasern liegt bei 60–80/min.', 0, 'Ventrikuläre Ersatzrhythmen: ca. 20–40/min.'),
    ('Die Verzögerung im AV-Knoten ermöglicht die vollständige Ventrikelfüllung durch die Vorhofkontraktion.', 1, 'PQ-Zeit 120–200 ms.'),
    ('Der Ramus interventricularis anterior entspringt der rechten Koronararterie.', 0, 'Er entspringt der linken Koronararterie (Hauptstamm).'),
], ANAT + '; ' + PHYS, 1),

mtf('BAS-03', T, 'Sauerstoffbindungskurve', 'Sauerstoffbindungskurve des Hämoglobins:', [
    ('Azidose, Hyperkapnie, Hyperthermie und erhöhtes 2,3-BPG verschieben die Kurve nach rechts.', 1, 'Bohr-Effekt u. a.'),
    ('Eine Rechtsverschiebung erleichtert die Sauerstoffabgabe im Gewebe.', 1, 'Geringere Affinität bei gleichem PO₂.'),
    ('Der P50 von adultem Hämoglobin liegt bei etwa 27 mmHg.', 1, 'P50 = PO₂ bei 50 % Sättigung.'),
    ('Kohlenmonoxid verschiebt die Kurve der verbleibenden Bindungsstellen nach rechts.', 0, 'Nach links – O₂ wird schlechter abgegeben.'),
    ('Fetales Hämoglobin hat eine geringere O₂-Affinität als adultes Hämoglobin.', 0, 'Höhere Affinität (Linksverschiebung) – Übernahme von O₂ aus dem mütterlichen Blut.'),
], PHYS, 1),

mtf('BAS-04', T, 'Atemphysiologie', 'Atemphysiologie:', [
    ('Die funktionelle Residualkapazität (FRC) ist das Volumen nach normaler Exspiration und das O₂-Reservoir während einer Apnoe.', 1, 'Grundlage der Präoxygenierung.'),
    ('In Rückenlage, bei Adipositas und in der Schwangerschaft nimmt die FRC zu.', 0, 'Die FRC nimmt ab – schnellere Desaturation.'),
    ('Der anatomische Totraum beträgt beim Erwachsenen ca. 2 ml/kg (≈ 150 ml).', 1, 'Leitende Atemwege ohne Gasaustausch.'),
    ('Bei gleichem Atemminutenvolumen verbessert eine höhere Atemfrequenz die alveoläre Ventilation.', 0, 'Flache, schnelle Atmung erhöht den Totraumanteil.'),
    ('Hauptatemantrieb beim Gesunden ist der PaCO₂ (über H⁺ an zentralen Chemorezeptoren).', 1, 'Hypoxie-Antrieb über periphere Rezeptoren ist nachrangig.'),
], PHYS, 1),

mtf('BAS-05', T, 'Kreislaufphysiologie', 'Kreislaufphysiologie:', [
    ('Der mittlere arterielle Druck ergibt sich näherungsweise aus Herzzeitvolumen × systemischem Gefäßwiderstand.', 1, 'Ohmsches Gesetz des Kreislaufs (plus ZVD).'),
    ('Nach Frank-Starling steigt das Schlagvolumen mit zunehmender Vorlast bis zu einem Plateau.', 1, 'Dehnung der Sarkomere.'),
    ('Bei Blutdruckabfall steigert der Barorezeptorreflex Herzfrequenz und Gefäßtonus.', 1, 'Sympathikus ↑, Vagus ↓.'),
    ('Der linke Ventrikel wird überwiegend in der Systole durchblutet.', 0, 'Überwiegend in der Diastole.'),
    ('Eine Tachykardie verlängert die Diastolendauer überproportional.', 0, 'Sie verkürzt vor allem die Diastole – weniger Füllung und Koronarperfusion.'),
], PHYS, 1),

mtf('BAS-06', T, 'Hirndurchblutung', 'Zerebrale Perfusion:', [
    ('Zerebraler Perfusionsdruck = MAP − ICP.', 1, 'Bei höherem ZVD: MAP − ZVD.'),
    ('Die Autoregulation hält die Hirndurchblutung etwa zwischen MAP 60 und 150 mmHg konstant.', 1, 'Bei chronischer Hypertonie nach rechts verschoben.'),
    ('Pro 1 mmHg PaCO₂-Abfall sinkt die Hirndurchblutung um ca. 2–4 %.', 1, 'Daher keine prophylaktische Hyperventilation.'),
    ('Der normale intrakranielle Druck des Erwachsenen liegt bei 20–30 mmHg.', 0, 'Normal ca. 5–15 mmHg; > 20–22 mmHg behandlungsbedürftig.'),
    ('Der zentrale Venendruck hat keinen Einfluss auf den Hirndruck.', 0, 'Venöse Abflussbehinderung erhöht den ICP.'),
], PHYS + '; ' + ROSSAINT, 1),

mtf('BAS-07', T, 'Säure-Basen-Haushalt', 'Säure-Basen-Haushalt:', [
    ('Normwerte arteriell: pH 7,35–7,45, PaCO₂ 35–45 mmHg, HCO₃⁻ 22–26 mmol/l.', 1, 'Basis jeder BGA-Interpretation.'),
    ('Eine metabolische Azidose wird respiratorisch durch Hyperventilation kompensiert.', 1, 'Kussmaul-Atmung.'),
    ('Anionenlücke = Na⁺ − (Cl⁻ + HCO₃⁻), normal ca. 8–12 mmol/l.', 1, 'Erhöht bei Laktat, Ketonen, toxischen Alkoholen.'),
    ('Rezidivierendes Erbrechen führt typischerweise zur metabolischen Azidose.', 0, 'Zur metabolischen (hypochlorämischen) Alkalose.'),
    ('Bei Azidose sinkt das Serumkalium typischerweise.', 0, 'Es steigt (H⁺/K⁺-Austausch).'),
], PHYS, 1),

mtf('BAS-08', T, 'Volumen & Sauerstofftransport', 'Körperwasser, Blutvolumen und Sauerstofftransport:', [
    ('Das Blutvolumen beträgt beim Erwachsenen ca. 70 ml/kg, beim Neugeborenen ca. 80–90 ml/kg.', 1, 'Kinder verlieren relativ schnell kritische Volumina.'),
    ('Etwa 60 % des Körpergewichts sind Wasser, davon zwei Drittel intrazellulär.', 1, 'Extrazellulär: interstitiell + Plasma.'),
    ('Von 1 l NaCl 0,9 % verbleiben nach Umverteilung ca. 750 ml intravasal.', 0, 'Nur ca. 20–25 % (≈ 200–250 ml).'),
    ('Glukose 5 % wirkt nach Verstoffwechselung wie freies Wasser und eignet sich nicht zur Volumentherapie.', 1, 'Verteilt sich im gesamten Körperwasser.'),
    ('Plasmaproteine (v. a. Albumin) bestimmen vor allem den hydrostatischen Druck in den Kapillaren.', 0, 'Sie bestimmen den kolloidosmotischen (onkotischen) Druck.'),
], PHYS + '; ' + MARINO, 1),

mtf('BAS-09', T, 'Thermoregulation', 'Thermoregulation und Wärmehaushalt:', [
    ('Der Hypothalamus ist das zentrale Thermoregulationszentrum.', 1, 'Sollwert-Steuerung.'),
    ('Wärme geht überwiegend über Strahlung verloren, daneben über Konvektion, Verdunstung und Konduktion.', 1, 'Nasse Kleidung und Wind steigern den Verlust massiv.'),
    ('Kältezittern sistiert typischerweise unterhalb von ca. 32 °C.', 1, 'Übergang in Hypothermie-Stadium II.'),
    ('Säuglinge erzeugen Wärme vor allem durch Kältezittern.', 0, 'Durch zitterfreie Thermogenese im braunen Fettgewebe.'),
    ('Alkohol schützt vor Auskühlung durch periphere Vasokonstriktion.', 0, 'Alkohol wirkt vasodilatierend – fördert Wärmeverlust.'),
], PHYS, 1),

mtf('BAS-10', T, 'Fetaler Kreislauf', 'Fetaler Kreislauf und Umstellung nach der Geburt:', [
    ('Der Ductus arteriosus verbindet Truncus pulmonalis und Aorta.', 1, 'Umgeht die nicht belüftete Lunge.'),
    ('Das Foramen ovale ermöglicht beim Fetus einen Rechts-links-Shunt auf Vorhofebene.', 1, 'Schließt funktionell mit Druckumkehr nach der Geburt.'),
    ('Mit der Lungenentfaltung sinkt der pulmonalvaskuläre Widerstand.', 1, 'Belüftung und O₂ dilatieren die Lungengefäße.'),
    ('Hypoxie und Azidose beim Neugeborenen senken den pulmonalen Widerstand.', 0, 'Sie erhöhen ihn – Gefahr der persistierenden pulmonalen Hypertonie.'),
    ('Die präduktale SpO₂ wird am linken Arm gemessen.', 0, 'An der rechten Hand.'),
], PHYS + '; ' + ERC_NLS, 1),

mtf('BAS-11', T, 'Schwangerschaftsphysiologie', 'Physiologische Veränderungen in der Schwangerschaft:', [
    ('Das Blutvolumen steigt um ca. 40–50 %.', 1, 'Blutverluste werden lange kompensiert.'),
    ('Die FRC nimmt ab und der O₂-Verbrauch zu – Schwangere desaturieren schneller.', 1, 'Großzügig präoxygenieren.'),
    ('Der PaCO₂ ist physiologisch erhöht.', 0, 'Erniedrigt (ca. 30 mmHg) durch progesteronbedingte Hyperventilation.'),
    ('Durch Verdünnung sinkt der Hb leicht („physiologische Anämie“).', 1, 'Plasmavolumen steigt stärker als Erythrozytenmasse.'),
    ('Die Magenentleerung ist beschleunigt, das Aspirationsrisiko geringer.', 0, 'Verzögert, Ösophagussphinkter schwächer – höheres Aspirationsrisiko.'),
], PHYS + '; ' + ROSSAINT, 1),

mtf('BAS-12', T, 'Anatomie für Zugänge', 'Anatomische Landmarken für Notfallzugänge:', [
    ('Die proximale Tibia medial der Tuberositas tibiae ist ein Standard-Punktionsort für den i.o.-Zugang.', 1, 'Flache Knochenfläche, gut tastbar.'),
    ('Der proximale Humerus (Tuberculum majus) ermöglicht i.o. hohe Flussraten.', 1, 'Herznah.'),
    ('Die V. jugularis externa verläuft über dem M. sternocleidomastoideus und eignet sich für die periphere Notfallpunktion.', 1, 'Kopftieflage füllt die Vene.'),
    ('In der Leiste liegt die A. femoralis medial der V. femoralis.', 0, 'Von lateral nach medial: Nerv, Arterie, Vene („NAV“).'),
    ('Bei zu medialer Punktion im 2. ICR droht eine Verletzung der A. thoracica interna.', 1, 'Medioklavikulär bleiben.'),
], ANAT, 1),

match('BAS-13', T, 'Hirnnerven', 'Ordne dem Hirnnerv die Funktion zu.', [
    ['N. oculomotorius (III)', 'Pupillenverengung (parasympathisch)'],
    ['N. trigeminus (V)', 'afferenter Schenkel des Kornealreflexes'],
    ['N. facialis (VII)', 'mimische Muskulatur'],
    ['N. vagus (X)', 'parasympathische Versorgung des Herzens'],
    ['N. hypoglossus (XII)', 'Zungenmotorik'],
], 'Lichtstarre weite Pupille bei Einklemmung: Kompression des N. oculomotorius.', ANAT, 1),

match('BAS-14', T, 'Rezeptoren', 'Ordne dem Rezeptor die Hauptwirkung zu.', [
    ['α₁', 'Vasokonstriktion'],
    ['β₁', 'positiv inotrop und chronotrop'],
    ['β₂', 'Bronchodilatation'],
    ['M₂ (Herz)', 'negativ chronotrop'],
    ['M₃', 'Bronchokonstriktion und Sekretion'],
], 'Grundlage zum Verständnis von Katecholaminen, Atropin und β-Mimetika.', PHARM + '; ' + PHYS, 1),

match('BAS-15', T, 'EKG-Abschnitte', 'Ordne dem EKG-Abschnitt seine Bedeutung zu.', [
    ['P-Welle', 'Vorhoferregung'],
    ['PQ-Zeit', 'AV-Überleitung (120–200 ms)'],
    ['QRS-Komplex', 'Kammererregung (< 120 ms)'],
    ['ST-Strecke und T-Welle', 'Kammerrepolarisation'],
    ['QT-Zeit', 'gesamte Kammeraktion, frequenzabhängig'],
], 'QT frequenzkorrigiert beurteilen (QTc).', PHYS, 1),

match('BAS-16', T, 'Ableitungen', 'Ordne den EKG-Ableitungen die Herzregion zu.', [
    ['II, III, aVF', 'inferior'],
    ['V1–V2', 'septal'],
    ['V3–V4', 'anterior'],
    ['I, aVL, V5–V6', 'lateral'],
    ['V7–V9', 'posterior'],
], 'Grundlage der Infarktlokalisation.', PHYS + '; ' + SMITH, 1),

match('BAS-17', T, 'Koronararterien', 'Ordne dem Koronargefäß das Versorgungsgebiet zu.', [
    ['Ramus interventricularis anterior (RIVA)', 'Vorderwand und vorderes Septum'],
    ['Ramus circumflexus (RCX)', 'Lateralwand'],
    ['Rechte Koronararterie (RCA)', 'inferiore Wand und rechter Ventrikel'],
    ['Hauptstamm', 'Großteil des linken Ventrikels'],
    ['Ramus diagonalis', 'anterolaterale Wand'],
], 'Variabel je nach Versorgungstyp.', ANAT, 2),

match('BAS-18', T, 'Lungenvolumina', 'Ordne dem Lungenvolumen den typischen Wert (70 kg) zu.', [
    ['Tidalvolumen', 'ca. 500 ml'],
    ['Anatomischer Totraum', 'ca. 150 ml'],
    ['Residualvolumen', 'ca. 1,2–1,5 l'],
    ['Funktionelle Residualkapazität', 'ca. 2,5 l'],
    ['Vitalkapazität', 'ca. 4,5–5 l'],
], 'FRC = Residualvolumen + exspiratorisches Reservevolumen.', PHYS, 2),

match('BAS-19', T, 'Elektrolyte im EKG', 'Ordne der Elektrolytstörung das EKG-Zeichen zu.', [
    ['Hyperkaliämie', 'hohe, spitze T-Wellen'],
    ['Hypokaliämie', 'U-Welle, ST-Senkung'],
    ['Hypokalzämie', 'QT-Verlängerung'],
    ['Hyperkalzämie', 'QT-Verkürzung'],
    ['Hypomagnesiämie', 'erhöhtes Torsade-Risiko'],
], 'Elektrolyte bei Rhythmusstörungen immer mitdenken.', PHYS + '; ' + SMITH_K, 2),

cloze('BAS-20', T, 'Sauerstoffgehalt', 'Sauerstoffgehalt: CaO₂ = 1,34 × Hb × {0} + 0,003 × {1}. Sauerstoffangebot: DO₂ = CaO₂ × {2}.', [
    ['SaO₂', ['FiO₂', 'SvO₂', 'P50']],
    ['PaO₂', ['PaCO₂', 'FiO₂', 'PAO₂']],
    ['Herzzeitvolumen', ['Atemminutenvolumen', 'Blutvolumen', 'Herzfrequenz']],
], 'Hb und Sättigung bestimmen den Gehalt – der gelöste Anteil ist klein.', PHYS, 1),

cloze('BAS-21', T, 'Chemorezeptoren', 'Zentrale Chemorezeptoren reagieren auf {0} im Liquor; periphere Chemorezeptoren im {1} reagieren vor allem auf {2}.', [
    ['H⁺ (CO₂)', ['O₂', 'Laktat', 'Kalium']],
    ['Glomus caroticum', ['Hypothalamus', 'Sinusknoten', 'Kleinhirn']],
    ['Hypoxämie', ['Hyperkapnie allein', 'Hypothermie', 'Hypertonie']],
], 'Periphere Rezeptoren reagieren auch auf Azidose.', PHYS, 1),

cloze('BAS-22', T, 'Normwerte', 'Normwerte Erwachsener in Ruhe: Herzfrequenz {0}/min, Atemfrequenz {1}/min, MAP {2} mmHg.', [
    ['60–100', ['40–60', '100–140', '20–40']],
    ['12–20', ['4–8', '25–35', '30–40']],
    ['70–105', ['40–60', '120–140', '150–180']],
], 'Abweichungen in Kombination mit Klinik bewerten.', PHYS, 1),

cloze('BAS-23', T, 'O₂-Konstanten', 'Die Hüfner-Zahl beträgt {0} ml O₂ pro g Hb; physikalisch gelöst sind {1} ml O₂ pro dl Blut und mmHg PaO₂.', [
    ['1,34', ['0,34', '13,4', '3,14']],
    ['0,003', ['0,03', '0,3', '3,0']],
], 'Bei PaO₂ 100 mmHg sind nur 0,3 ml/dl gelöst.', PHYS, 1),

cloze('BAS-24', T, 'Erregungsleitung', 'Erregungsleitung: Sinusknoten → {0} → His-Bündel → {1} → Purkinje-Fasern.', [
    ['AV-Knoten', ['Tawara-Schenkel', 'Purkinje-Fasern', 'Koronarsinus']],
    ['Tawara-Schenkel', ['AV-Knoten', 'Bachmann-Bündel', 'Sinusknoten']],
], 'Rechter und linker Tawara-Schenkel – Schenkelblöcke.', PHYS, 1),

cloze('BAS-25', T, 'Fick-Prinzip', 'Fick-Prinzip: Herzzeitvolumen = {0} ÷ (CaO₂ − {1}).', [
    ['O₂-Verbrauch (VO₂)', ['CO₂-Produktion', 'Atemminutenvolumen', 'O₂-Angebot']],
    ['CvO₂', ['SaO₂', 'PaO₂', 'FiO₂']],
], 'Grundlage der SvO₂ als Hinweis auf das Verhältnis von Angebot und Verbrauch.', PHYS, 2),

cloze('BAS-26', T, 'Kindlicher Atemweg', 'Beim Säugling liegt der Kehlkopf {0} als beim Erwachsenen, die Epiglottis ist relativ {1}, und die Zunge ist im Verhältnis zur Mundhöhle {2}.', [
    ['höher', ['tiefer', 'gleich hoch', 'weiter dorsal']],
    ['groß und weich', ['klein und starr', 'verknöchert', 'fehlend']],
    ['groß', ['klein', 'gleich groß', 'unbedeutend']],
], 'Gerader Spatel und Neutralposition sind daher beim Säugling oft günstiger.', ERC_PLS + '; ' + ANAT, 1),

num('BAS-27', T, 'MAP', 'Blutdruck 135/75 mmHg. Mittlerer arterieller Druck nach der Näherungsformel (mmHg)?', 'mmHg', 95, 1,
    'MAP ≈ Diastole + ⅓ × (Systole − Diastole) = 75 + 20 = 95 mmHg.', PHYS, 1),
num('BAS-28', T, 'CPP', 'MAP 80 mmHg, ICP 25 mmHg. Zerebraler Perfusionsdruck (mmHg)?', 'mmHg', 55, 0,
    'CPP = 80 − 25 = 55 mmHg – unter dem Zielbereich von ca. 60–70 mmHg.', PHYS, 1),
num('BAS-29', T, 'Sauerstoffgehalt', 'Hb 12 g/dl, SaO₂ 98 %, PaO₂ 100 mmHg. Arterieller Sauerstoffgehalt CaO₂ (ml/dl)?', 'ml/dl', 16.1, 0.2,
    '1,34 × 12 × 0,98 = 15,8 + 0,003 × 100 = 0,3 → ≈ 16,1 ml/dl.', PHYS, 2),
num('BAS-30', T, 'Sauerstoffangebot', 'CaO₂ 16 ml/dl, Herzzeitvolumen 5 l/min. Sauerstoffangebot DO₂ (ml/min)?', 'ml/min', 800, 10,
    '16 ml/dl × 10 (dl → l) × 5 l/min = 800 ml/min.', PHYS, 2),
num('BAS-31', T, 'Anionenlücke', 'Na⁺ 140, Cl⁻ 100, HCO₃⁻ 12 mmol/l. Anionenlücke (mmol/l)?', 'mmol/l', 28, 0,
    '140 − (100 + 12) = 28 → erhöht: Additionsazidose (z. B. Laktat, Ketone, toxische Alkohole).', PHYS, 2),
num('BAS-32', T, 'Winter-Formel', 'Metabolische Azidose mit HCO₃⁻ 12 mmol/l. Erwarteter PaCO₂ bei adäquater respiratorischer Kompensation (Winter-Formel, mmHg)?', 'mmHg', 26, 2,
    'PaCO₂ = 1,5 × HCO₃⁻ + 8 (± 2) = 26 mmHg. Höher: zusätzliche respiratorische Azidose (Erschöpfung!).', PHYS, 2),
num('BAS-33', T, 'Blutvolumen', 'Mann, 80 kg. Geschätztes Blutvolumen (ml) bei 70 ml/kg?', 'ml', 5600, 100,
    '80 × 70 = 5600 ml; ein Verlust von 30 % entspricht ≈ 1,7 l.', PHYS, 1),
num('BAS-34', T, 'Alveoläre Ventilation', 'AF 15/min, Tidalvolumen 500 ml, Totraum 150 ml. Alveoläre Ventilation (l/min)?', 'l/min', 5.25, 0.1,
    '(500 − 150) × 15 = 5250 ml/min = 5,25 l/min.', PHYS, 2),

order('BAS-35', T, 'Erregungsleitung', 'Bringe die Stationen der Erregungsleitung in die richtige Reihenfolge.', [
    'Sinusknoten', 'Vorhofmyokard', 'AV-Knoten', 'His-Bündel', 'Tawara-Schenkel', 'Purkinje-Fasern'],
    'Blockierungen sind auf jeder Ebene möglich (SA-, AV-, Schenkelblock).', PHYS, 1),
order('BAS-36', T, 'Atemweg von oral', 'Ordne die Strukturen des Atemwegs von oral nach distal.', [
    'Mundhöhle', 'Oropharynx', 'Kehlkopfeingang mit Epiglottis', 'Stimmritze (Glottis)', 'Trachea', 'Carina', 'Hauptbronchus'],
    'Die Glottis ist beim Erwachsenen die engste Stelle.', ANAT, 1),
order('BAS-37', T, 'Blutfluss', 'Ordne den Weg des Blutes ab dem rechten Vorhof.', [
    'Rechter Vorhof', 'Rechter Ventrikel', 'Truncus pulmonalis', 'Lungenkapillaren', 'Lungenvenen', 'Linker Vorhof', 'Linker Ventrikel', 'Aorta'],
    'Paradoxe Embolien nutzen ein offenes Foramen ovale (Vorhofebene).', ANAT, 1),

img('BAS-38', T, 'Sauerstoffbindungskurve', 'odc', 'Kurve B ist gegenüber Kurve A nach rechts verschoben. Welche Situation passt zu Kurve B?', [
    'Fieber mit metabolischer Azidose',
    'Kohlenmonoxid-Vergiftung',
    'Akzidentelle Hypothermie',
    'Fetales Hämoglobin'],
    'Rechtsverschiebung (P50 ↑): Azidose, Hyperkapnie, Hyperthermie, 2,3-BPG ↑. Linksverschiebung: Alkalose, Hypothermie, CO, HbF.', PHYS, 1),
img('BAS-39', T, 'Sauerstoffbindungskurve', 'odc', 'Kurve A zeigt normales adultes Hämoglobin. Welcher P50 (PO₂ bei 50 % Sättigung) ist eingezeichnet?', [
    'ca. 27 mmHg', 'ca. 40 mmHg', 'ca. 60 mmHg', 'ca. 13 mmHg'],
    'P50 ≈ 27 mmHg; bei 60 mmHg ist Hb bereits zu ca. 90 % gesättigt (Plateau).', PHYS, 1),
img('BAS-40', T, 'Frank-Starling', 'starling', 'Kurve A zeigt einen gesunden Ventrikel. Was beschreibt Kurve B am ehesten?', [
    'Verminderte Kontraktilität (z. B. Herzinsuffizienz)',
    'Positive Inotropie (z. B. Dobutamin)',
    'Reine Hypovolämie bei normaler Pumpfunktion',
    'Höhere Vorlast bei gleicher Kontraktilität'],
    'Die Kurve verschiebt sich nach unten bei geringerer Kontraktilität (auch erhöhte Nachlast). Hypovolämie oder Vorlastzunahme bewegen den Arbeitspunkt nur entlang derselben Kurve.', PHYS, 1),
]
