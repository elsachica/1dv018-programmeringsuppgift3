# Uppgift 3 – Djup + Bredd först sökning (DFS och BFS)

## Beskrivning

I den här uppgiften har jag implementerat djupet-först (DFS) och bredden-först (BFS) sökning för både riktade och oriktade grafer.

Programmet kan:
- Kontrollera om det finns en väg mellan två noder
- Visa själva vägen
- Iterera över vägens noder

Klasserna fungerar för båda graf-typerna från uppgift 2 och bygger på en gemensam basklass `SearchPaths`.

## Kom igång
```bash
# VIKTIGT: Stå i programmeringsuppgift3 mappen och kör:
python3 uppgift3/main.py
```

## Resultat

Programmet visar hur BFS hittar den kortaste vägen (i antal steg), medan DFS går så djupt som möjligt innan den backar.

### Exempel på utskrift:

```text
----------------Oriktad graf----------------

----- Relationer mellan noder: -----
0 -> [1, 3]
1 -> [0, 2, 4]
2 -> [1, 5]
3 -> [0, 6]
4 -> [1]
5 -> [2, 7, 8]
6 -> [3, 8]
7 -> [5]
8 -> [6, 5]

Antal noder: 9
Antal bågar: 9

BFS från nod 0:
  Väg till nod 8: [0, 3, 6, 8]
  Väg till nod 7: [0, 1, 2, 5, 7]
  Väg till nod 4: [0, 1, 4]

DFS från nod 0:
  Väg till nod 8: [0, 1, 2, 5, 8]
  Väg till nod 7: [0, 1, 2, 5, 7]

-------------Riktad graf-------------

----- Relationer mellan noder: -----
0 -> [1, 3]
1 -> [2, 4]
2 -> [5]
3 -> [6]
4 -> []
5 -> [7, 8]
6 -> [8]
7 -> []
8 -> []

Antal noder: 9
Antal bågar: 9

BFS från nod 0:
  Väg till nod 8: [0, 3, 6, 8]
  Väg till nod 7: [0, 1, 2, 5, 7]
  Väg till nod 4: [0, 1, 4]

DFS från nod 0:
  Väg till nod 8: [0, 1, 2, 5, 8]
  Väg till nod 7: [0, 1, 2, 5, 7]
```