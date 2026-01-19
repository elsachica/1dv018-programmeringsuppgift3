# Rapport - Uppgift 1: Hybridsortering (Quicksort + Heapsort)

## Syfte
Syftet med uppgiften var att skapa en hybridsortering som kombinerar quicksort och heapsort. Tanken är att quicksort används i början eftersom den oftast är snabbare, men om rekursionen blir för djup så byter algoritmen till heapsort för att undvika att fastna i quicksorts sämre fall, alltså när listan redan är delvis sorterad. 

## Metod
Jag började med att implementera quicksort med medianen av tre som pivot-värde. Medianen av tre betyder att man väljer pivot genom att titta på tre element (första, mitten och sista) och tar medianen av dessa. Det gör att man får ett bättre pivot-värde och undviker att listan delas ojämnt. Funktionen tar en paramenter depth, som anger hur långt ner i rekursionen quicksort ska gå innan den byter till heapsort. Jag testade olika värden för depth (2, 4, 8, 16, 32) och mätte tiden det tog att sortera listor med olika storlekar (från 10 000 till 150 000 element).

## Resultat:
Testerna visar att ett lägre djup (2–8) ger snabbare sortering än högre djup (16–32).
När djupet blev för högt (t.ex. 16 eller 32) tog sorteringen längre tid, eftersom quicksort då hann arbeta mer innan heapsort tog över, vilket inte behövdes för slumpmässig data.

| Djup | Liststorlek | Tid (sek) |
| ---- | ----------- | --------- |
| 2    | 10 000      | 0.0020    |
| 2    | 150 000     | 0.0430    |
| 4    | 150 000     | 0.0470    |
| 8    | 150 000     | 0.0596    |
| 16   | 150 000     | 0.0963    |
| 32   | 150 000     | 0.1251    |

### Graf
![Graf för uppgift 1](uppgift3_uppgift1.png)

Grafen visar tydligt att tiden ökar ju större djupet blir.

## Analys
För slumpmässig data fungerar quicksort väldigt bra, eftersom den snabbt kan dela upp listan i mindre delar. Heapsort behövs mest som en säkerhetslösning om listan redan är sorterad eller nästan sorterad, då kan quicksort annars bli väldigt långsam. I mina tester verkar ett djup på mellan 2 och 8 vara en bra balanspunkt. Om man går djupare än så blir skillnaden liten eller till och med negativ, eftersom quicksort redan gör ett sånt bra jobb på egen hand i de flesta fallen.

## Slutsats
Hybridsorteringar är effektiva eftersom de kombinerar styrkorna från två olika algoritmer. I denna uppgiften såg jag att ett lägre djup (2-8) gav bäst reslutat för slumpmässig data. Quicksort gör det mesta av arbetet snabbt, medan heapsort finns som backup för att stabilisera prestandan i sämre fall.

## Kom igång
```bash
# VIKTIGT: Stå i programmeringsuppgift3 mappen och kör:
python3 uppgift1/main.py
```