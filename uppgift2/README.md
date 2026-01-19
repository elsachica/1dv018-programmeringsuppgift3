# Uppgift 2 – Graf (Directed & Undirected)

## Beskrivning

I denna uppgift har jag implementerat en riktad och oriktad graf med närhetslistor (adjacency lists).

Programmet kan:
- Visa antal noder och bågar
- Lägga till och ta bort bågar
- Visa graden (antal grannar) för en nod
- Visa hela grafen

Två klasser används:
- `DirectedGraph` – riktad graf
- `UndirectedGraph` – oriktad graf  
Båda ärver från basklassen `Graph`.

## Kom igång
```bash
# VIKTIGT: Stå i programmeringsuppgift3 mappen och kör:
python3 -m uppgift2.main
```

## Resultat

### Oriktad graf:

```text
Grafen:
0: [1(w=1.0), 2(w=1.0)]
1: [0(w=1.0), 3(w=1.0)]
2: [0(w=1.0)]
3: [1(w=1.0)]
Antal noder: 4
Antal bågar: 3
Grad av nod 0: 2
Grannar till nod 0: [(1,1.0),(2,1.0)]
Efter att ta bort bågen 0-1:
0: [2(w=1.0)]
1: [3(w=1.0)]
2: [0(w=1.0)]
3: [1(w=1.0)]
```

### Riktad graf:

```text
Grafen:
0: [1(w=1.0), 2(w=1.0)]
1: [3(w=1.0)]
2: []
3: []
Antal noder: 4
Antal bågar: 3
Efter att ta bort bågen 0->1:
0: [2(w=1.0)]
1: [3(w=1.0)]
2: []
3: []
```