### Elektriciteitsproductie over Drie Centrales

Een energiebedrijf moet elk uur precies voldoen aan de vraag naar elektriciteit. Het beschikt over drie centrales: A, B en C. Hoe harder een centrale draait, hoe duurder elke extra megawatt wordt (meer brandstofverbruik per MW, slijtage, koeling...). De productiekost per uur van elke centrale is daarom kwadratisch in het geproduceerde vermogen x (in MW):

| Centrale | Kost per uur (euro) | Minimum (MW) | Maximum (MW) |
|---|---|---|---|
| A | `20·x + 0.05·x²` | 0 | 300 |
| B | `25·x + 0.02·x²` | 0 | 200 |
| C | `30·x + 0.01·x²` | 50 | 400 |

- De totale productie moet **exact** gelijk zijn aan de vraag: 600 MW.
- Centrale C moet om technische redenen altijd minstens 50 MW leveren.

**Opdracht**

1. Stel de totale kostfunctie op en schrijf ze in de vorm die OSQP verwacht: minimaliseer `½ xᵀPx + qᵀx`. Let op de factor ½!
2. Stel de constraints op. Denk na over hoe je een **gelijkheid** (vraag = aanbod) uitdrukt met de onder- en bovengrenzen `l` en `u` van OSQP.
3. Bepaal met OSQP hoeveel elke centrale moet produceren om de totale kost te minimaliseren. Druk het vermogen per centrale en de totale kost per uur af.
4. Bereken voor elke centrale de marginale kost (de afgeleide van haar kostfunctie) in het optimum. Wat valt je op? Welke centrale wijkt af, en waarom?
5. Giet je code in een wrapperfunctie die de kostcoëfficiënten, de minimum- en maximumcapaciteiten en de vraag als parameters krijgt. Gebruik ze om de optimale verdeling te berekenen bij een vraag van 400 MW, 800 MW en 1000 MW. Wat gebeurt er bij 1000 MW?

**Puntenverdeling**
- Correcte kostfunctie en matrices P en q: 5p
- Goede constraints (vraag, minimum en maximum): 4p
- Werkende code met oplossing: 4p
- Interpretatie marginale kosten (vraag 4): 2p
- Wrappercode met variabele parameters en testscenario's: 5p
