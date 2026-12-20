# Raportti: MCP ja skillsit

## 1. Playwright MCP:n käyttö ja löydetyt ongelmat
Aluksi käynnistys kaatui `spawn npx ENOENT` -virheeseen, koska Node.js oli vain WSL:ssä eikä Windowsissa. Korjauksen jälkeen palvelin toimi ja löysi 25 työkalua.

Agentti pelasi kaikki kolme pelimuotoa selaimella läpi odotetusti. Ongelmina näkyivät vain kosmeettinen `/favicon.ico` 404-virhe ja palvelimen pysähtyminen kerran testin alussa ennen uudelleenkäynnistystä.

## 2. Skillsin automaattinen käyttö
Agentti alkoi tarkistaa käyttöliittymää ilman erillistä `/ui-testaus`-komentoa, joten se otti skillsin todennäköisesti käyttöön itsekseen (en tarkistanut jokaista työvaihetta). Kuvausta ei tarvinnut muuttaa, koska siinä mainittiin selkeästi käyttöliittymän testaaminen ja tarkistaminen, mikä luultavasti auttoi agenttia tunnistamaan tilanteen.

## 3. Milloin käytän mitäkin
- Ohjetiedosto (AGENTS.md): projektin perussäännöt, jotka ovat aina mukana.
- Prompt-tiedosto: käsin `/`-komennolla ajettava homma, kuten katselmointi.
- Skill: toistuva tehtäväkohtainen ohje, joka latautuu vain tarvittaessa eikä vie muuten kontekstia.