### Productieplanning met Dalende Verkoopprijs

Dezelfde fabriek produceert opnieuw smartphones (S) en tablets (T) op twee machines: Montage (M) en Inspectie (I).

- Elke smartphone vereist 2 uur op de montage en 1 uur op de inspectie.
- Elke tablet vereist 1 uur op de montage en 2 uur op de inspectie.
- Er zijn 120 uur beschikbaar op de montage en 80 uur op de inspectie.
- Er kan geen negatief aantal toestellen geproduceerd worden.

Deze keer is de markt echter niet onbeperkt: hoe meer toestellen de fabriek op de markt brengt, hoe lager de prijs die ze ervoor kan vragen.

- De verkoopprijs van een smartphone is `250 - S` euro, de productiekost is 100 euro per stuk.
- De verkoopprijs van een tablet is `300 - 2T` euro, de productiekost is 100 euro per stuk.

**Opdracht**

1. Stel de winstfunctie op als functie van S en T. Werk ze uit tot een kwadratische functie en schrijf ze in de vorm die OSQP verwacht: minimaliseer `½ xᵀPx + qᵀx`. Let op de factor ½!
2. Bepaal met OSQP hoeveel smartphones en tablets de fabriek moet produceren om de winst te maximaliseren. Druk de aantallen en de totale winst af.
3. Welke machine wordt volledig benut, en welke niet? Vergelijk met de lineaire versie van deze oefening, waar de winst per stuk vast was (150 en 200 euro). Leg in één of twee zinnen uit waarom het resultaat verschilt.
4. Giet je code in een wrapperfunctie die de basisprijzen, de prijsdalingen per stuk, de productiekosten, het machineverbruik per toestel en de beschikbare machine-uren als parameters krijgt. Test je functie met een tweede scenario, bijvoorbeeld 100 uur op de inspectie in plaats van 80.

**Puntenverdeling**
- Correcte winstfunctie en matrices P en q: 5p
- Goede constraints (machines + niet-negatief): 4p
- Werkende code met oplossing: 4p
- Interpretatie (vraag 3): 2p
- Wrappercode met variabele parameters: 5p
