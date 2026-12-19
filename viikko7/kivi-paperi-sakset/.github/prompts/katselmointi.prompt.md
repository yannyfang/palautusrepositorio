---
description: Katselmoi koko projektin koodi
agent: agent
---

Katselmoi tämän projektin koko koodi ja raportoi löydökset.

## Työskentelytapa

- Katselmointi kohdistuu koko projektiin. Älä rajaa sitä git diffiin eli viimeisimpiin muutoksiin.
- Muodosta ensin luettelo projektin kaikista lähdekoodi- ja testitiedostoista ja käy jokainen niistä läpi.
- Tee katselmointi itse. Älä delegoi sitä aliagentille.
- Älä muuta yhtään tiedostoa katselmoinnin aikana.

## Tarkasteltavat näkökulmat

1. Suunnitteluperiaatteet (materiaalin osa 4), erityisesti toisteisuus ja turhat riippuvuudet.
2. Testien kattavuus ja laatu.
3. Tietoturva: onko sovellus käynnistetty debug=True-asetuksella, onko koodissa kovakoodattuja salaisuuksia ja validoidaanko käyttäjän syöte.

## Raportin muoto

- Käsittele jokainen näkökulma omassa osiossaan. Jos jostain näkökulmasta ei löydy huomautettavaa, kerro se ja perustele.
- Kerro jokaisesta löydöksestä tiedosto, rivit ja korjausehdotus.
- Luettele raportin lopussa kaikki läpikäydyt tiedostot.