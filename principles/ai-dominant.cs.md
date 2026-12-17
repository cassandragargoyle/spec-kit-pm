---
id: ai-dominant
name: AI-Dominant Project
language: cs
translation_of: ai-dominant.md
authoritative: false
precedence: "Anglická verze ai-dominant.md má přednost; při jakémkoli rozporu platí ona."
translated: 2026-12-17
---

# AI-Dominant Project (Projekt s převažující AI)

> Překlad pro pohodlí čtenáře. **Přednost má [anglická verze](ai-dominant.md).**

## Prohlášení

Když je hlavní dodávanou věcí schopnost AI, řiď projekt podle důkazů o její kvalitě: dohodni, jak se
výsledek měří, dřív než se začne stavět, prokaž ho na skutečných datech dřív, než se investuje,
a od začátku plánuj provoz.

## Proč

Běžný software požadavek buď splňuje, nebo ne. AI systém má pravdu jen v určitém podílu případů, ten
podíl na začátku nikdo nezná, závisí na datech zákazníka a v provozu se mění. Projekt, který slíbí
funkci a termín a na kvalitu se podívá až při akceptaci, to zjistí pozdě a nemá dohodnuto, podle
čeho poznat, že je hotovo.

## Kdy použít

- Přínos stojí a padá s kvalitou výstupu AI: odpovědí, předpovědí, rozpoznávání, vytvořeného obsahu
  nebo činů agenta
- Kvalita na datech zákazníka není předem známá
- Podle výstupu budou lidé rozhodovat nebo jednat

## Kdy nepoužít

- AI je jen nástroj týmu, například na psaní kódu nebo zápisů
- AI je okrajová funkce a dodávka dává smysl i bez ní
- Jen se kupuje licence hotového AI produktu a jeho kvalitu nikdo neovlivní; pak použijte kroky 1, 5 a 6

## Kroky

```text
Vymezení → Data → Průkaz ──ano──→ Vybudování → Zavedení → Provoz
                     │                                       │
                     └── zastavit nebo vymezit znovu         └── kvalita klesá: zpět k Datům nebo Průkazu
```

### 1. Vymezení (*Frame*)

**Cíl:** shodnout se, co se řeší, jak se měří úspěch a co stojí chyba.

1. Popište rozhodnutí nebo práci, kterou má AI zlepšit, a jak se dělá dnes, v číslech.
2. Položte si otázku, zda je AI potřeba. Pravidlo, formulář nebo vyhledávání je levnější, pokud stačí.
3. Sepište druhy chyb, kdo každou ponese a které nesmějí nastat nikdy.
4. Zvolte měřítka kvality s hranicí pro **pokračování** a pro **zastavení** a určete, kdo rozhodne.
5. Zařaďte použití podle platné legislativy, v EU podle AI Actu (nařízení 2024/1689) a ochrany
   osobních údajů, a zapište roli organizace, například poskytovatel nebo zavádějící subjekt.

**Výsledek:** výchozí stav, měřítka s hranicemi, seznam chyb a právní zařazení v Charteru
a specifikaci.

**Brána:** sponzor přijímá, že projekt smí po *Průkazu* skončit, a rozpočet fází do něj je oddělený.

### 2. Data

**Cíl:** vědět, že data existují, smějí se použít a odpovídají skutečnosti.

1. Ověřte přístup ke skutečným datům, ne jen k jejich popisu.
2. Vyjasněte práva, osobní údaje, důvěrnost a kde se data smějí zpracovávat.
3. Sestavte **hodnoticí sadu** ze skutečných případů, včetně obtížných a vzácných. Správné odpovědi
   určí lidé, kteří tu práci znají.
4. Hodnoticí sadu držte odděleně od všeho, co se používá při vývoji.

**Výsledek:** soupis dat s právy a hodnoticí sada s vlastníkem a verzí.

**Brána:** hodnoticí sadu schválili lidé, kteří budou výsledek používat.

### 3. Průkaz (*Prove*)

**Cíl:** levně zjistit, zda se hranic dá dosáhnout.

1. Postavte to nejjednodušší, co se dá změřit; bez integrace, bez rozhraní.
2. Změřte to na hodnoticí sadě proti dnešnímu způsobu práce i proti nejjednodušší alternativě.
3. Čtěte chyby, ne jen průměry. Chyby, které nesmějí nastat nikdy, projděte jednu po druhé.
4. Odhadněte náklady na jeden případ v provozu a dobu odezvy.

**Výsledek:** naměřené hodnoty s verzí modelu, promptů a dat.

**Brána:** rozhodnutí v decision logu: pokračovat, vymezit znovu, nebo zastavit. Zastavení je tady
úspěšný výsledek kroku.

### 4. Vybudování (*Build*)

**Cíl:** z prokázaného jádra udělat systém, na který se dá spolehnout.

1. Navrhněte lidský dohled: kdo co kontroluje, co u toho vidí a jak výstup odmítne.
2. Navrhněte chování při nejistotě a selhání: odmítnout, předat člověku, použít náhradní postup.
3. Zabezpečte systém: přístupová práva, nedůvěryhodné vstupy, například pokyny skryté v dokumentech,
   meze toho, co smí agent udělat, a únik dat k dodavateli modelu.
4. Hodnocení udělejte opakovatelné a spouštějte ho při každé změně modelu, promptu, dat nebo nástrojů.
5. Zaznamenávejte vstupy, výstupy a verze v mezích ochrany osobních údajů.

**Výsledek:** integrovaný systém, automatizované hodnocení, provozní pokyny.

**Brána:** hranice platí v integrovaném systému, nejen v pokusu.

### 5. Zavedení (*Introduce*)

**Cíl:** bezpečně si navzájem zvyknout, lidé na systém a systém na provoz.

1. Rozšiřujte po stupních: nejdřív souběžně bez účinku, potom jako návrh, který člověk potvrdí,
   a samostatně jen tam, kde je chyba levná a vratná.
2. Naučte uživatele, co systém neumí a jak chybu nahlásit.
3. Měřte skutečné používání a jak často lidé výstup opravují, nejen spokojenost.

**Výsledek:** výsledky každého stupně, zaškolení uživatelé.

**Brána:** každý širší stupeň se schvaluje podle naměřených výsledků předchozího.

### 6. Provoz (*Operate*)

**Cíl:** udržet kvalitu, až projektový tým odejde.

1. Jmenujte vlastníka kvality, odděleně od provozovatele technologie.
2. Sledujte kvalitu, náklady a změny vstupních dat, s mezemi, při jejichž překročení se jedná.
3. Počítejte se změnou nebo ukončením modelu jeho dodavatelem: hodnocení zopakujte a mějte cestu zpět.
4. Hodnoticí sadu rozšiřujte o chyby nalezené v provozu.

**Výsledek:** provozní plán s vlastníkem, mezemi, rozpočtem a postupem vypnutí.

**Brána:** vlastník systém přebírá, včetně prostředků k opakovanému hodnocení.

## Kontroly

| # | Kdy | Otázka | Důkaz |
| --- | --- | ------ | ----- |
| 1 | Než začne Charter platit | Existují měřítka s hranicemi pro pokračování a zastavení? | Kritéria úspěchu |
| 2 | Než začne Charter platit | Je dnešní výsledek znám v číslech? | Výchozí stav se zdrojem |
| 3 | Než začne Charter platit | Je použití zařazené podle platné legislativy? | Záznam s datem a autorem |
| 4 | Před *Průkazem* | Potvrdili uživatelé hodnoticí sadu a je držena odděleně? | Verze a schválení |
| 5 | Před *Vybudováním* | Rozhodlo se podle naměřených hodnot? | `D-…` s měřením |
| 6 | Před *Zavedením* | Je jasné, kdo výstup kontroluje a jak ho odmítne? | Provozní pokyny |
| 7 | Před *Zavedením* | Vyzkoušelo se zneužití a nedůvěryhodné vstupy? | Zpráva z testů |
| 8 | Před akceptací | Platí hranice ve skutečném provozu? | Měření za dohodnuté období |
| 9 | Před uzavřením | Existuje vlastník kvality s rozpočtem a způsobem, jak systém vypnout? | Provozní plán |

## Způsoby selhání

| Vypadá to jako | Ve skutečnosti je to |
| -------------- | -------------------- |
| Přesvědčivá ukázka | Vybrané příklady; zbytek nikdo nezměřil |
| „Přesnost 95 %" | Měřeno na snadných případech nebo na datech použitých při vývoji |
| Pilot, který nikdy nekončí | Nikdo nedohodl hranici pro zastavení |
| „Kontroluje to člověk" | Nikdo na to nemá čas a lidé potvrzují všechno |
| Akceptováno a předáno | Po změně modelu hodnocení nikdo nezopakuje |
| Pevná cena za pevnou kvalitu | Riziko neznámého se prodalo dřív, než proběhl *Průkaz* |

## Kombinace

### S principem Copy & Adapt

Podobné dříve dodané řešení ušetří většinu práce, ale **prokázaná kvalita se nepřenáší**: měřila se
na jiných datech.

| Část předlohy | Převzít | Co se musí udělat tady |
| ------------- | ------- | ---------------------- |
| Architektura, integrace, provoz | Ano | Porovnat podmínky jako v *Přizpůsobení* |
| Měřítka, postup hodnocení, seznam chyb | Ano, nejcennější část | Hranice dohodnout znovu |
| Prompty, konfigurace, nástroje | Jako výchozí bod | Vyhodnotit na místních datech |
| Natrénovaný nebo doladěný model | Jen s právem k němu | Ověřit, jaká data v sobě nese, vyhodnotit |
| Hodnoticí sada, trénovací data | Ne, pokud k nim není výslovné právo | Sestavit z místních případů |
| Naměřená kvalita a přínos | Jen jako odhad | Změřit znovu |

Společné pořadí kroků:

1. *Identifikace* společně s *Vymezením*: předloha se posuzuje podle naměřené kvality, ne podle ukázky.
2. *Převzetí*, potom *Data*.
3. *Přizpůsobení* společně s *Průkazem*: převzaté řešení se nejdřív změří **beze změny**. Výsledek
   ukáže, co se opravdu musí přizpůsobit.
4. *Vybudování* a *Zavedení* v sobě obsahují *Ověření*.
5. *Provoz* společně se *Standardizací*: součástí vzoru je postup hodnocení a jeho výsledky.

## Záznam

Vede se v `principles/ai-dominant.md` v adresáři projektu (`artifact_directory`). Pro založení
použijte anglickou šablonu, zde je její překlad:

```markdown
# AI-Dominant Project — <project-id>

## 1. Vymezení

- **Práce, která se má zlepšit:** <…>
- **Proč nestačí jednodušší řešení:** <…>
- **Právní zařazení:** <…>, role <poskytovatel / zavádějící subjekt>, posoudil <Jméno> dne <RRRR-MM-DD>

| Měřítko | Dnes | Zastavit pod | Pokračovat od | Zdroj |
| ------- | ---- | ------------ | ------------- | ----- |
| <…> | <…> | <…> | <…> | <S-…> |

| Chyba | Kdo ji ponese | Přípustnost |
| ----- | ------------- | ----------- |
| <…> | <…> | <nikdy / nejvýše …> |

## 2. Data

| Data | Právo použít | Osobní údaje | Ověřeno |
| ---- | ------------ | ------------ | ------- |
| <…> | <Opora> | <ano / ne> | <RRRR-MM-DD> |

Hodnoticí sada: verze <…>, <počet> případů, schválil <Jméno>

## 3. Měření

| Datum | Fáze | Model a verze | Hodnoticí sada | Výsledek | Rozhodnutí |
| ----- | ---- | ------------- | -------------- | -------- | ---------- |
| <…> | <Průkaz / Vybudování / Zavedení / Provoz> | <…> | <…> | <…> | <D-…> |

## 4. Provoz

- **Vlastník kvality:** <Jméno>
- **Opakování hodnocení:** <při každé změně / měsíčně>
- **Vypnutí:** <kdo a jak>
```
