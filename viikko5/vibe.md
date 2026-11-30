# Vibe-koodaus: Ohtuvaraston web-käyttöliittymän raportti

## Päätyikö Copilot toimivaan ja hyvään ratkaisuun?
Kyllä. Copilot teki Flask-sovelluksen, jolla voi luoda varastoja, listata ne saldoineen sekä lisätä ja ottaa tavaraa.

## Miten varmistin, että ratkaisu toimii?
Hain Copilotin haaran koneelleni, ajoin testit komennolla `uv run pytest` ja käynnistin sovelluksen. Kokeilin selaimessa. Tarkistin diffistä, että `varasto.py` pysyi ennallaan. Merge-vaiheen jälkeen CI meni läpi.

## Tekikö agentti testit, ja olivatko ne hyviä?
Kyllä, ensimmäisellä kierroksella 30 ja toisen jälkeen 36 testiä. Testit olivat selkeitä. Aukkoja löytyi, mutta pyysin korjaamaan katselmoinnissa, ja Copilot teki ne.

## Oliko koodi selkeää?
Kyllä. Koodi oli lyhyttä ja jaettu järkevästi: reitit Flaskissa, varastologiikka `Varasto`-luokassa ja ulkoasu templatessa. Syötteet validoitiin web-kerroksessa, kuten issuessa pyysin.

## Opinko jotain uutta?
- Tarkka issue tuotti hyvän tuloksen: Copilot teki validoinnin oikein jo ensimmäisellä kerralla.
- Agentti tekee sen, mitä pyydetään, mutta ei välttämättä mieti käyttäjää.
- Läpi menevät testit eivät riitä: niistä puuttui 404-, kahden varaston ja osittaisen oton testit.
- Agentin koodi pitää lukea ja kokeilla itse, koska se ei ole omaa koodia.
- Pieneen tehtävään vibekoodaus sopi hyvin, mutta isommassa järjestelmässä tarvittaisiin tarkempi spesifikaatio ja enemmän katselmointia.
  
## Muuta
Request changes -valintaa ei voinut käyttää, koska pull request oli omalla nimelläni, joten tein katselmoinnin Comment-valinnalla ja mainitsin `@copilot`. Copilot reagoi siihen normaalisti.
