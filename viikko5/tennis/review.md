# Copilotin katselmointi

## Mitä Copilot huomasi
Copilot huomasi kaksi virhettä, joissa refaktorointi muutti ohjelman toimintaa:
1. `won_point` vertasi pelaajan nimeen `player1_name` eikä merkkijonoon `"player1"`.
2. Voittoviestissä näkyi pelaajan nimi (`Win for Alice`) eikä `player1` tai `player2`.

## Olivatko ehdotukset hyviä
Kyllä. Refaktoroinnin ei pitäisi muuttaa toimintaa. Korjasin molemmat palauttamalla merkkijonot `"player1"` ja `"player2"`.

## Hyödyllisyys
Katselmointi oli hyödyllinen. Testit menivät läpi, koska ne käyttävät vain nimiä `player1` ja `player2`, joten en olisi huomannut virhettä itse. Copilot ei maininnut, että testit eivät kata muita nimiä.

## Verrattuna ihmiseen
Copilotin kommentit olivat asiallisia ja neutraaleja, mutta se ei tuntenut kurssin vaatimuksia. Ihmisen antaessa palautetta kannattaa puhua koodista eikä tekijästä, perustella kommentit ja ehdottaa korjausta.
