# Uppgift 4 – Dijkstras algoritm

## Beskrivning

I den här uppgiften har jag implementerat Dijkstras algoritm, som hittar den kortaste vägen från en startnod till alla andra noder i en graf. Algoritmen fungerar för både riktade och oriktade grafer, och kan hantera bågar med olika vikter. Om inga vikter anges, antas vikten vara 1.0.

## Kom igång
```bash
# VIKTIGT: Stå i programmeringsuppgift3 mappen och kör:
python3 uppgift4/main.py
```

## Resultat

Programmet kör tre exempel:
1. Oriktad graf med vikter
2. Riktad graf med vikter
3. Graf utan vikter (alla vikter blir då 1.0)

### Exempel på utskrift:

```text
-------------Dijkstra på oriktad graf-------------

Kortaste vägar från nod 0:
  Till nod 0: avstånd = 0.0, väg = [0]
  Till nod 1: avstånd = 4.0, väg = [0, 1]
  Till nod 2: avstånd = 2.0, väg = [0, 2]
  Till nod 3: avstånd = 3.0, väg = [0, 2, 3]
  Till nod 4: avstånd = 8.0, väg = [0, 2, 3, 5, 4]
  Till nod 5: avstånd = 6.0, väg = [0, 2, 3, 5]
  Till nod 6: avstånd = 11.0, väg = [0, 2, 3, 5, 7, 6]
  Till nod 7: avstånd = 10.0, väg = [0, 2, 3, 5, 7]
  Till nod 8: avstånd = 12.0, väg = [0, 2, 3, 5, 7, 8]

Iterator över väg 0->5:
  -> 0  -> 2  -> 3  -> 5 (totalt avstånd: 6.0)

-------------Dijkstra på riktad graf-------------

Kortaste vägar från nod 0:
  Till nod 0: avstånd = 0.0, väg = [0]
  Till nod 1: avstånd = 3.0, väg = [0, 1]
  Till nod 2: avstånd = 5.0, väg = [0, 1, 2]
  Till nod 3: avstånd = 7.0, väg = [0, 3]
  Till nod 4: avstånd = 8.0, väg = [0, 3, 4]
  Till nod 5: avstånd = 9.0, väg = [0, 1, 2, 5]
  Till nod 6: avstånd = 12.0, väg = [0, 3, 6]
  Till nod 7: avstånd = 16.0, väg = [0, 3, 4, 7]
  Till nod 8: avstånd = 11.0, väg = [0, 1, 2, 5, 8]

-------------Dijkstra utan vikter (vikt = 1.0)-------------

Kortaste vägar från nod 0:
  Till nod 0: avstånd = 0.0, väg = [0]
  Till nod 1: avstånd = 1.0, väg = [0, 1]
  Till nod 2: avstånd = 2.0, väg = [0, 1, 2]
  Till nod 3: avstånd = 1.0, väg = [0, 3]
  Till nod 4: avstånd = 2.0, väg = [0, 1, 4]
  Till nod 5: avstånd = 3.0, väg = [0, 1, 2, 5]
  Till nod 6: avstånd = 2.0, väg = [0, 3, 6]
  Till nod 7: avstånd = 3.0, väg = [0, 1, 4, 7]
  Till nod 8: avstånd = 4.0, väg = [0, 1, 2, 5, 8]
```