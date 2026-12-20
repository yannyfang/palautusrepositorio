# Oma MCP-palvelin

Tein MCP-palvelimen, jossa on työkalut top_scorers, team_players ja query_players.

## Ongelmat

- top_scorers palautti tyhjän listan, koska URL oli väärä (puuttui `.txt`).
- VS Code ei löytänyt komentoa `uv`, koska se oli auki Windowsissa mutta uv oli WSL:ssä. Avasin projektin WSL-tilassa.
- Palvelin oli "Disabled", joten Start-nappia ei näkynyt. Piti valita Enable Server (Workspace).

## Osasiko agentti käyttää työkaluja oikein?

Ei kokonaan. Agentti ei kutsunut palvelimen työkaluja, vaan ajoi projektin koodin itse. Vastaus oli silti oikein: Adam Fox, Jonny Brodzinski ja Alexis Lafrenière.

## Miten docstringit vaikuttivat?

Kokeilin muuttaa docstringejä, mutta en huomannut selvää eroa. Agentti ei käyttänyt työkaluja, joten docstringeillä ei ollut vaikutusta.

## Riskit

- Jos palvelin voisi muuttaa dataa, agentti voisi muuttaa tai poistaa jotain väärin. Tärkeisiin toimintoihin pitäisi kysyä lupa.
- Jos data tulisi epäluotettavasta lähteestä, siinä voisi olla piilotettuja ohjeita (prompt injection), joita agentti voisi totella.