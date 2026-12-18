# Formaat van een samenvatting

Elke samenvatting staat in `samenvattingen/<boek-id>.txt`. Het boek-id komt uit `books.json` (bijvoorbeeld `geld001`).
Na het schrijven: `python3 tools/build.py` zet alles om naar `content.json` en controleert het formaat.

## Doel
Een diepgaande maar efficiënte samenvatting waar je ongeveer een kwartier over leest (2200 tot 2800 woorden).
Na het lezen moet je het boek echt begrijpen: de opbouw, de belangrijkste ideeën, de voorbeelden en de levenslessen.

## Regels
- Nederlands, spreek de lezer aan met 'je'. Helder, concreet, met voorbeelden uit het boek.
- Alles in eigen woorden. Geen letterlijke citaten uit het boek (een paar woorden is de grens).
- Verzin niets. Noem alleen voorbeelden, onderzoeken en verhalen waarvan je zeker weet dat ze in het boek staan. Twijfel je, laat het weg.
- Geen exacte hoofdstuktitels verzinnen: gebruik beschrijvende namen voor de delen.
- Geen markdown in de tekst zelf, geen emoji.

## Opbouw van het bestand
```
# <Titel precies zoals in books.json>
T: <label>, <label> | <stijl>
H: één zin waarom dit boek de moeite waard is
K: de kern van het boek in één krachtige zin
O: waar gaat het over: auteur, aanpak, voor wie, 110 tot 150 woorden
P: <naam deel 1> :: één zin over wat dit deel behandelt
P: ... (5 tot 7 delen, in de volgorde van het boek, evenveel als de ## hoofdstukken hieronder)
## <naam deel 1>
- <titel kaart> :: 90 tot 120 woorden met uitleg en een concreet voorbeeld
- ... (3 tot 4 kaarten per deel)
## <naam deel 2>
...
LES: <levensles> :: één zin uitleg   (5 tot 6 regels)
DOE: een kleine, concrete actie       (3 regels)
VRAAG: een reflectievraag             (2 regels)
```

## Labels (regel T:)
Met de labels koppelt de app een boek aan de antwoorden die iemand bij de kennismaking geeft. Kies 1 tot 4 labels die echt bij de kern van het boek horen, en precies één stijl.

- Rust: piekeren, tegenslag, stress, zin
- Geld: beleggen, geldgedrag, vermogen, economie
- Werk: focus, leiden, overtuigen, leren
- Ondernemen: idee, proberen, groeien, bedrijf (het verhaal van een bedrijf of ondernemer)
- Mensen: liefde, gesprek, contact, zelfkennis
- Lijf: slaap, voeding, gezond, stress
- Wereld: geschiedenis, natuur, denken (waarom mensen doen wat ze doen), macht (macht, geld en politiek)
- Groei: gewoontes, kiezen, durven, tijd
- Stijl, na de streep: verhaal, praktisch, diep of onderzoek

Zie `samenvattingen/geld001.txt` als voorbeeld.
