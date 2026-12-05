# Startseite Dr. Pokornik – optimiert (SEO, GEO, einheitliche Breite)

## Dateien
| Datei | Wofür |
|---|---|
| `startseite.txt` | **Fertiger WPBakery-Code** → Seite im Backend-Editor als „Klassischer Modus“ öffnen, alles ersetzen, speichern |
| `pk-styles.css` | CSS → Customizer → Zusätzliches CSS (ersetzt das alte Inline-`<style>` aus dem Raw-HTML) |
| `schema.json` | Lesbare Version des strukturierten Daten-Blocks (steckt schon in `startseite.txt`) |
| `startseite.template.txt` + `build.py` | Quelle; nach Textänderungen `python3 build.py` → FAQ-Schema bleibt synchron |

## Was geändert wurde

**Einheitliche Breite**
- Alle Sektionen sind jetzt `stretch_row` mit Klasse `pk-sec`; Inhalt überall exakt 1200 px (per CSS, Variable `--pk-max`).
- Entfernt: die `margin: 70px`-Custom-CSS einzelner Reihen, die 100vw-Hack-Sektion „Leistungsspektrum“, normale (nicht gestreckte) Reihen dazwischen → keine springenden Breiten mehr.
- Entfernt: 6 leere Reihen/Spalten/Textblöcke (u. a. „Einblick – Herzlich Willkommen“ mit leerer Inner-Row, leere `pk-doctor`-Reihe).

**Telefon / Online-Buchung (vorher ~8 CTAs, jetzt 2 Stellen)**
- Hero: 1 Hauptbutton „Erstberatung online buchen“ + Telefonnummer als Zweitbutton (klickbar `tel:`).
- Ende: eine kombinierte Sektion „Kontakt & Anfahrt“ (Adresse, Telefon, Mail, Öffis, Zeiten, 1 Buchungsbutton).
- Gestrichen: separate Kontakt-/Zeiten-Reihe oben, Doppel-CTA am Ende („Online-Termin / Kontakt“), eigene „Lage“-Sektion, 4. Digital-Karte. Die Online-Buchung ist in der Digital-Sektion nur noch erklärt, ohne Extra-Button.

**SEO**
- Echte Überschriften-Hierarchie: genau **ein H1** („Kieferorthopädie & Zahnregulierung in Wien-Alsergrund“), H2 je Sektion, H3 für Karten.
- Preis-H2 als Suchanfrage formuliert: „Was kostet eine Zahnspange in Wien?“
- Preistabelle als echte `<table>`, Adresse als `<address>`, klickbare Telefon-/Mail-Links.
- Alle Animationen entfernt (v. a. Hero-Bild „top-to-bottom“ verzögerte das LCP; „bounce“ verursacht Layout-Shift). Doktorinnen-Bild `large` statt `full`.
- Links zu `wienapp.at/wp/...` (Testdomain!) durch relative Links ersetzt.

**GEO (Sichtbarkeit in ChatGPT, Perplexity, Google AI Overviews)**
- Neue Sektion „Kurz erklärt“: Antwort-zuerst-Absatz mit allen Kernfakten (Wer, Wo, Was, Preis) in ganzen Sätzen – genau das, was KI-Suchen zitieren.
- Faktenbox (Definition-Liste) mit Preisen, Zuschuss, Zeiten, Sprachen.
- „Stand: Dezember 2026“ bei den Preisen (Aktualitätssignal); Quelle ÖZÄK-Honorarrichtlinien genannt.
- JSON-LD: `Dentist` (Adresse, Öffnungszeiten, Sprachen, Preise als OfferCatalog), `Person` (Dr. Pokornik), `FAQPage` – automatisch aus den sichtbaren FAQ erzeugt.

## Bitte prüfen, bevor es live geht
1. **Links/URLs** – im eingefügten Code waren die Link-Ziele nicht enthalten; eingesetzt sind Annahmen:
   `/online-termin/`, `/festsitzende-zahnspange/`, `/transparente-zahnspange/`, `/herausnehmbare-zahnspange/`, `/mini-schrauben/`, `/dr-pokornik/`, `/datenschutz/`, `/leistungsspektrum/...` → an echte Slugs anpassen (Suchen & Ersetzen).
2. **Domain im Schema**: `https://dr-pokornik.at` in `build.py` (Zeile `SITE`) – ggf. ändern und `python3 build.py` neu laufen lassen.
3. **Sprachen**: Vorher widersprüchlich (einmal DE/RU/EN, dreimal DE/RU). Jetzt überall **Deutsch, Russisch, Englisch** – falls Englisch nicht stimmt, an 4 Stellen + Schema (`"en"`) entfernen. Der Chat-Assistent bleibt „Deutsch und Russisch“.
4. **Doppeltes Schema vermeiden**: Gibt Yoast/Rank Math schon ein `LocalBusiness`/`Dentist` aus, dort deaktivieren oder den `Dentist`-Teil hier streichen.
5. **Alt-Texte** der Bilder 348 und 360 in der Mediathek setzen, z. B. „Kieferorthopädie-Ordination Dr. Pokornik, Wien 1090“ / „Dr. med. dent. Svitlana Pokornik“.
6. **„Weitere Leistungen“** (allgemeine Zahnmedizin) verwässert eine reine Kieferorthopädie-Seite etwas – bewusst kompakt und weit unten platziert. Wenn die Seite nur für „Zahnspange Wien“ ranken soll: Sektion ganz weglassen.
7. **Meta-Title/Description** (im SEO-Plugin), Vorschlag:
   - Title: `Kieferorthopädie Wien 1090 – Zahnspange Alsergrund | Dr. Pokornik` (≈60 Zeichen)
   - Description: `Zahnspangen für Kinder, Jugendliche & Erwachsene in Wien-Alsergrund. IOTN-Diagnostik € 350, Fixpreise, Kassenzuschuss. Termin online buchen.`
