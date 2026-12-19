# Raportti: Web-käyttöliittymä agentin avulla

## 1. Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?
Kyllä. Varmistuin tästä ajamalla Robot Framework -testit, jotka menivät kaikki läpi.

## 2. Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?
Tuskin lainkaan. `AGENTS.md`:n avulla agentti hoiti työt itsenäisesti, ja pysähtyi vain kerran kysymään Gitin tekijätietoja commitia varten.

## 3. Kuinka hyviä agentin tekemät testit olivat?
Testit menivät läpi ja kattoivat peruskäytön sekä uuden lopetuslogiikan. Katselmoinnissa kuitenkin huomattiin, että yksikkötestit ja virhetilojen testit puuttuivat.

## 4. Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?
Pääosin selkeää, vaikka osa uudesta koodista tuntui hankalalta, luultavasti siksi, että se on minulle vielä uutta. Vanhaa pelilogiikkaa hyödynnettiin suoraan `web.py`:n kautta, ja tekoälylogiikkaa muutettiin vasta lopun bugikorjauksessa (`5336fcd`).

## 5. Oliko itse tehtävän muutoksen tekeminen helppoa?
Kyllä. Uuden lopetuslogiikan (vähintään 3 voittoa ja 2 voiton johto) lisääminen itse oli helppoa.

## 6. Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?
Pääosin kyllä: se kävi läpi 14 tiedostoa, ei muuttanut koodia ja jakoi raportin vaadittuihin osioihin. Muutamia pikkupuutteita jäi (toisteisuutta ja riippuvuuksia ei kuitattu erikseen, ja muutamasta kohdasta puuttui rivinumero tai korjausehdotus). En muuttanut prompt-tiedostoa, koska raportti oli riittävän hyvä.

## 7. Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?
Löydökset olivat aiheellisia:

- Bugi (`tekoaly_parannettu.py:43`): `k > p or k > s` ei etsinyt maksimia. Korjasin tämän agentilla (`5336fcd`).
- Jaettu tila (`web.py:27, 103`): Pisteet olivat sekä sanakirjassa että `Tuomari`-oliossa.
- Testit (`kivi_paperi_sakset.robot`): Yksikkötestit ja virhetilojen testit puuttuivat.
- Tietoturva (`web.py`): Ei kriittisiä ongelmia; CSRF-suojauksen puute mainittiin pienenä riskinä.

## 8. Mitä uutta opit?
Opin, kuinka paljon agentti pystyy tekemään puolestani, kun sille antaa selkeät ohjeet ja oikeudet myös komentoihin sekä commiteihin. Huomasin myös, etteivät läpi menneet testit yksin takaa virheetöntä koodia, vaan katselmoinnista on oikeasti hyötyä.