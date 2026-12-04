# wienapp.at – Korrektur-Paket zum Website-Audit (12/2026)

Die Website liegt nicht in diesem Repository (WordPress o. Ä.). Dieses Paket enthält
alle Änderungen aus dem Audit in einspielbarer Form. Reihenfolge wie im Audit.
`[ECKIGE KLAMMERN]` = Angabe, die nur die Praxis liefern kann – **nicht raten**.

| Datei | Zweck |
|---|---|
| `redirects.htaccess` | 301 für `kontakt-2`, `dr-svitlana-pokornik-2`, `datenschutz-2` (Apache) |
| `redirects-redirection-plugin.csv` | dasselbe als Import für das Plugin „Redirection“ |
| `schema-dentist.html` | JSON-LD `Dentist` für alle Seiten |
| `schema-faq.html` | JSON-LD `FAQPage` für `/faq/` |
| `head-og-hreflang.html` | Open Graph + hreflang-Muster |
| `chat-widget-a11y.js` | `aria-label` für den Senden-Button des Chats |
| `texte.md` | alle Textänderungen zum Einfügen (H1, Meta, Alt, Preise, Heilversprechen …) |

---

## 1. Rechtliches & Platzhalter (zuerst – mit Dr. Pokornik und Jurist/Ärztekammer)

Keine Rechtsberatung. Die folgenden Punkte brauchen Angaben der Praxis:

**Impressum**
- [ ] Platzhalter „Verleihungsstaat bestätigen“ ersetzen (Staat, in dem der Titel/die Berufsberechtigung verliehen wurde).
- [ ] „Aufsichtsbehörde“ befüllen oder Überschrift entfernen ([BEHÖRDE] – mit Kammer klären).
- [ ] Kammerzugehörigkeit klarstellen (ÖZÄK / Landeszahnärztekammer Wien) und Mitgliedsnummer ergänzen: [NR].
- [ ] Unternehmensgegenstand ergänzen, z. B. „Zahnärztliche Ordination mit Schwerpunkt Kieferorthopädie“.
- [ ] Berufsrechtliche Vorschriften verlinken (Zahnärztegesetz, Zahnärztekammergesetz, Standesregeln – auf ris.bka.gv.at bzw. zahnaerztekammer.at).
- [ ] Öffnungszeiten entfernen oder exakt auf die einheitliche Angabe setzen (siehe `texte.md` → Öffnungszeiten).

**Datenschutz**
- [ ] Kennzeichnung „Entwurf“ entfernen – erst nach Prüfung.
- [ ] Hoster + Serverstandort: [ANBIETER, LAND]; AV-Vertrag vorhanden? [JA/NEIN]
- [ ] KI-Anbieter für Chat und Voicebot: [ANBIETER, LAND]; AV-Vertrag; Drittlandsübermittlung (Art. 44 ff. DSGVO, z. B. EU-US Data Privacy Framework / SCC).
- [ ] Voicebot: Werden Gespräche aufgezeichnet/transkribiert? [JA/NEIN], Speicherdauer [X Tage], Hinweis zu Beginn des Anrufs.
- [ ] Gesundheitsdaten in Chat/Telefon: Rechtsgrundlage (Art. 9 Abs. 2 DSGVO) festlegen; Hinweis im Chat „Bitte keine Befunde/Gesundheitsdetails eingeben“ erwägen.
- [ ] Rolle von softdent (Praxissoftware/Online-Termin?) und AV-Vertrag.
- [ ] Speicherdauern je Verarbeitung; vollständige Cookie-Liste (Banner-Tool exportieren).

**Dr. Pokornik – „Über mich“**
- [ ] Platzhalter durch freigegebenen Text ersetzen: Ausbildung [UNI, JAHR], Fachausbildung Kieferorthopädie, Berufserfahrung, Mitgliedschaften, Sprachen.

## 2. Struktur & Technik

- [ ] **Duplikate:** In WordPress die Hauptseiten auf `kontakt`, `dr-svitlana-pokornik`, `datenschutz` setzen, „-2“-Varianten löschen, dann `redirects.htaccess` **oder** CSV einspielen. Canonical von `/kontakt/` muss danach `/kontakt/` sein (Yoast/Rank Math prüfen).
- [ ] Alle Menü- und Textlinks auf die Varianten ohne „-2“ umstellen (Plugin „Better Search Replace“: `kontakt-2/` → `kontakt/` usw., vorher Backup).
- [ ] **Menü:** „Kieferorthopädie“ → in „Startseite“ umbenennen (bis eine eigene Seite existiert). „FAQ“-Eintrag auf `/faq/` zeigen lassen (verlinkt derzeit auf sich selbst / falsches Ziel prüfen).
- [ ] **Sprachen:** Im Sprachumschalter (WPML/Polylang) die Übersetzungen je Seite verknüpfen, damit RU/UK/EN auf die passende Unterseite führen. FAQ und Profil: Sprachangabe auf „Deutsch, Russisch, Ukrainisch, Englisch“ angleichen – **nur falls in der Ordination tatsächlich alle vier gesprochen werden** [BESTÄTIGEN], sonst Umschalter reduzieren.
- [ ] **Überschriften:** genau eine H1 pro Seite; keine Sprünge (H2 → H3, nicht H4). Seitentitel auf Preise und FAQ als H1 statt Fließtext. Texte siehe `texte.md`.
- [ ] **Alt-Texte** siehe `texte.md`.
- [ ] **Schema / OG / hreflang:** `schema-dentist.html` global, `schema-faq.html` auf `/faq/`, `head-og-hreflang.html` als Muster. Test: search.google.com/test/rich-results.
- [ ] **Termin-Buttons:** überall einheitlich **„Termin buchen“** als Primär-Button (einer im Header, einer am Seitenende); „Termin vereinbaren“/„Online-Termin“ ersetzen.
- [ ] **Reste:** sichtbare `---` auf der Leistungsseite im Editor löschen.
- [ ] **Chat:** wenn das Widget keine Label-Option hat, `chat-widget-a11y.js` im Footer einbinden.

## 3. Inhalte

Alle Formulierungen in `texte.md`. Kurz: Leitbegriff + Praxisname festlegen, Öffnungszeiten vereinheitlichen, Leistungsseiten ausbauen, IOTN/Interzeptiv erklären, Preise datieren, Heilversprechen entschärfen, Meta-Descriptions neu, Anfahrt auf Startseite befüllen, Kontaktformular ergänzen.

## Nach dem Einspielen prüfen

- [ ] `/kontakt-2/` usw. liefern 301 → Ziel 200.
- [ ] Rich-Results-Test ohne Fehler; Search Console: Sitemap neu einreichen.
- [ ] Jede Seite: 1 × H1, `lang`-Attribut, hreflang wechselseitig.
- [ ] Keine Platzhalter mehr: Seitenquelltext nach `[`, `Platzhalter`, `Entwurf`, `bestätigen` durchsuchen.
