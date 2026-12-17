# Co je to Project Charter?

> Překlad pro pohodlí čtenáře. Zdrojem pravdy je [anglická verze](project-charter.md).

Project Charter je **jedna stránka, která říká, proč projekt existuje, kdo za něj odpovídá a kde
má hranice**. Vzniká dřív než plán a schvaluje ji sponzor. Česky se mu říká také zakládací
listina projektu.

![Smlouva a sponzor vedou k jedné stránce s cílem, rozsahem, mezemi, kritérii úspěchu, lidmi a oporou; teprve po schválení následuje specifikace, plán, rizika a úkoly](images/project-charter.cs.svg)

## Co v něm stojí

| Otázka | Část | Co napsat | Příklad |
| ------ | ---- | --------- | ------- |
| **Proč** | Cíl | Žádoucí stav jednou větou | Topení a světla ovládaná z jednoho místa dřív, než se rodina nastěhuje |
| **Co** | Rozsah | Co se dodá a co **ne** | Řídicí jednotka, čidla a zaškolení; ne nábytek |
| **Meze** | Omezení | Rozpočet, termín, předpisy, lidé, technologie | 300 000 Kč, hotovo do 30. června |
| **Úspěch** | Kritéria úspěchu | Jak se změří, že byl cíl splněn | Každý pokoj dosáhne nastavené teploty do 60 minut |
| **Kdo** | Lidé | Sponzor, právě jeden projektový manažer a všichni další zapojení | Sponzor Jan Novák, projektová manažerka Jana Nová |
| **Opora** | Zdroj pověření | Smlouva nebo rozhodnutí, o které se projekt opírá | Smlouva o instalaci z 10. dubna |

## Proč se ta jedna stránka vyplatí

- **Všichni myslí totéž.** Rozdílné představy o výsledku vyjdou najevo dřív, než se utratí peníze.
- **Je jasné, kdo rozhoduje.** Jeden jmenovitý člověk projekt řídí, jeden ho pověřuje.
- **Je podle čeho odmítnout.** Požadavek mimo rozsah je změna, ne laskavost.
- **AI agent zná své meze.** Plán a úkoly odvozuje ze schváleného textu, ne z domněnek.

## Co Charter není

| Dokument | Na co odpovídá | Vztah k Charteru |
| -------- | -------------- | ---------------- |
| Smlouva | Co si strany navzájem dluží | Charter na ni odkazuje a nenahrazuje ji |
| **Charter** | Smíme, kdo odpovídá, kde jsou hranice | |
| [Specifikace](../templates/project/specification.md) | Co přesně a kdy je hotovo | Nesmí Charter překročit |
| Plán | Kdy a v jakém pořadí | Odvozuje se ze specifikace |
| Úkoly | Kdo co udělá | Odvozují se z plánu |

## Jak vzniká

1. **Návrh** (`status: draft`): projektový manažer nebo AI agent ho napíše podle smlouvy nebo
   pověření. Co není známo, označí `<<TO FILL>>`, nikdy si to nedomýšlí.
2. **Schválení:** sponzor si ho přečte a souhlasí.
3. **Platnost** (`status: active`): brána se otevře a smí začít plánování.
4. **Změna:** jen výjimečně a se sponzorem. Podrobnosti se mění ve specifikaci.

Už běžící projekt napíše Charter zpětně podle stávající smlouvy — viz
[Gradual adoption](../workflows/gradual-adoption.md).

## Kam dál

- [Šablona s kompletními příklady](../templates/project/charter.md)
- [Iniciace projektu](../workflows/project-initiation.md), postup krok za krokem
