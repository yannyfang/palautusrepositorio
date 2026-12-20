---
name: ui-testaus
description: 'Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymän selaimella Playwright MCP:n avulla. Käytä aina, kun käyttöliittymää on muutettu tai kun pyydetään testaamaan tai tarkistamaan, toimiiko sovellus.'
---

1. Tarkista, vastaako sovellus osoitteessa `http://127.0.0.1:8000/`. Jos ei vastaa, käynnistä se projektin juuresta komennolla `uv run python src/web.py`.
2. Avaa sovellus selaimella Playwright MCP -työkaluilla ja testaa seuraavat tilanteet:
   - Kaikki kolme pelimuotoa: ihminen vastaan ihminen, ihminen vastaan tekoäly ja ihminen vastaan parannettu tekoäly.
   - Pelin päättyminen vasta, kun toisella on vähintään 3 voittoa ja kahden voiton johto, sekä pisteiden ja päättymisilmoituksen päivittyminen oikein.
   - Virheellinen syöte (esim. virheellinen pelimuoto tai siirto, tai yritys pelata ilman valittua pelimuotoa).
3. Tarkista myös konsoli- ja verkkovirheet (mainitse erikseen, ovatko ne kriittisiä vai kosmeettisia, kuten `favicon.ico` 404).
4. Raportoi tulokset selkeänä listana tai taulukkona, jossa näkyy jokainen testattu tilanne, lopputulos (läpi / epäonnistui) sekä mahdolliset havaitut ongelmat.