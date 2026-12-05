"""Erzeugt startseite.txt aus startseite.template.txt.

Die FAQ-Fragen/-Antworten werden direkt aus den [vc_toggle]-Elementen gelesen,
damit sichtbarer Text und Schema (FAQPage) immer identisch sind.
Aufruf:  python3 build.py
"""
import base64
import html
import json
import re
import urllib.parse
from pathlib import Path

HERE = Path(__file__).parent
SITE = "https://dr-pokornik.at"  # TODO: finale Domain prüfen

template = (HERE / "startseite.template.txt").read_text(encoding="utf-8")

faq = [
    {
        "@type": "Question",
        "name": html.unescape(q),
        "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a)},
    }
    for q, a in re.findall(r'\[vc_toggle title="([^"]+)"[^\]]*\](.*?)\[/vc_toggle\]', template, re.S)
]

schema = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Dentist",
            "@id": f"{SITE}/#ordination",
            "name": "Dr. med. dent. Svitlana Pokornik – Kieferorthopädie & Zahnregulierung Wien",
            "alternateName": "Dental Aesthetic 4 You",
            "url": f"{SITE}/",
            "telephone": "+43 699 13127147",
            "email": "ordination@dr-pokornik.at",
            "priceRange": "€€",
            "currenciesAccepted": "EUR",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Rögergasse 32/1–3",
                "postalCode": "1090",
                "addressLocality": "Wien",
                "addressRegion": "Wien",
                "addressCountry": "AT",
            },
            "areaServed": [
                {"@type": "Place", "name": "Wien-Alsergrund (9. Bezirk)"},
                {"@type": "City", "name": "Wien"},
            ],
            "hasMap": "https://www.google.com/maps/search/?api=1&query=R%C3%B6gergasse+32%2C+1090+Wien",
            "openingHoursSpecification": [
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Monday", "Thursday"],
                    "opens": "09:00",
                    "closes": "18:00",
                }
            ],
            "availableLanguage": ["de", "ru", "en"],
            "knowsAbout": [
                "Kieferorthopädie",
                "Zahnregulierung",
                "Festsitzende Zahnspange",
                "Transparente Zahnspange (Aligner)",
                "Herausnehmbare Zahnspange",
                "Mini-Schrauben",
                "IOTN-Diagnostik",
            ],
            "employee": {"@id": f"{SITE}/#dr-pokornik"},
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "Kieferorthopädie – Preise",
                "itemListElement": [
                    {"@type": "Offer", "name": n, "price": p, "priceCurrency": "EUR"}
                    for n, p in [
                        ("IOTN-Diagnostik", "350"),
                        ("Interzeptive Behandlung (Frühbehandlung)", "1800"),
                        ("Kieferorthopädische Hauptbehandlung (3 Jahresraten)", "6800"),
                        ("Kieferorthopädische Unterlagen inkl. Planung", "400"),
                        ("Bruch oder Entfernung einer Apparatur", "650"),
                    ]
                ],
            },
        },
        {
            "@type": "Person",
            "@id": f"{SITE}/#dr-pokornik",
            "name": "Svitlana Pokornik",
            "honorificPrefix": "Dr. med. dent.",
            "jobTitle": "Zahnärztin, Kieferorthopädie",
            "worksFor": {"@id": f"{SITE}/#ordination"},
            "knowsLanguage": ["de", "ru", "en"],
            "url": f"{SITE}/dr-pokornik/",
        },
        {
            "@type": "FAQPage",
            "@id": f"{SITE}/#faq",
            "mainEntity": faq,
        },
    ],
}

raw = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False, indent=1) + "</script>"
# WPBakery speichert vc_raw_html als base64(rawurlencode(html))
encoded = base64.b64encode(urllib.parse.quote(raw, safe="-_.~").encode()).decode()

(HERE / "schema.json").write_text(json.dumps(schema, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(HERE / "startseite.txt").write_text(template.replace("{{SCHEMA_B64}}", encoded), encoding="utf-8")
print(f"OK – {len(faq)} FAQ-Einträge, startseite.txt + schema.json geschrieben")
