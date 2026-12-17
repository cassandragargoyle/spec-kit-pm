---
language: cs
translation_of: README.md
authoritative: false
precedence: "Anglická verze README.md má přednost; při jakémkoli rozporu platí ona."
---

# Znalostní báze

> Překlad pro pohodlí čtenáře. **Přednost má [anglická verze](README.md).**

Katalog standardů, metodik, frameworků, přístupů, technik a nástrojů projektového řízení. Každá
položka je **modul**: adresář se strojově čitelným [manifestem](#manifest), díky kterému AI agent
modul najde a rozhodne, zda ho použít, a u dokumentovaných modulů s instrukcemi pro agenty i lidi.

Projekt nemusí jít podle jedné metodiky. [Profil projektu](../project-profiles/README.cs.md)
skládá moduly, které projekt používá, podle identifikátoru a jejich obsah nekopíruje.

## Žádná kopie zdrojů

Kit je nástroj, ne sbírka stažených textů. Mnoho zdrojů (normy ISO, PRINCE2, PMBOK Guide, SAFe,
knihy) je chráněno autorským právem nebo se prodává.

1. Modul popisuje svou položku stručně a vlastními slovy kitu.
2. Manifest jmenuje vlastníka zdroje, druh licence a způsob, jak zdroj legálně získat
   (`source`, `license`, `access`).
3. Žádný modul neobsahuje text, tabulky ani diagramy převzaté z licencovaného zdroje.
4. Modul, jehož použití potřebuje samotný licencovaný text, zůstává `catalogued`: normy a oficiální
   příručky jako ISO 21502, PRINCE2 nebo PMBOK Guide. Tým, který ho používá, potřebuje vlastní kopii.
5. Postup, který je široce popsán i v jiných zdrojích, může být `documented` vlastními slovy kitu,
   i když se jeho definující kniha nebo článek prodává (např. Stage-Gate nebo Lean Startup). Jeho
   instrukce jmenují zdroj v sekci *Source* a `license` dál říká, jak zdroj získat.

Údaje o licencích jsou shrnutím pro orientaci. Než se na ně spolehnete, ověřte aktuální
podmínky u zdroje.

## Kategorie

| Kategorie | Typ | Na jakou otázku odpovídá |
| --------- | --- | ------------------------ |
| Standard | `standard` | Jaké požadavky a principy máme respektovat? |
| Metodika | `methodology` | Jak konkrétně projekt řídíme? |
| Framework | `framework` | Jakou strukturu používáme a přizpůsobujeme? |
| Přístup | `approach` | Jakým způsobem k projektu přistupujeme? |
| Technika | `technique` | Jak provedeme konkrétní činnost? |
| Nástroj | `tool` | Čím činnost provádíme? |

Kategorie *nástroj* zatím nemá žádný modul; adresář `tools/` vznikne s prvním z nich.

## Modul

```text
body-of-knowledge/<adresář typu>/<id>/
  manifest.json     POVINNÝ — kontrakt: contracts/bok-module.schema.json
  instructions.md   POVINNÝ, když je status documented
  templates/        volitelný — šablony výstupů modulu
  schemas/          volitelný — JSON Schema strojově čitelných výstupů
  examples/         volitelný — vzorové příklady se syntetickými daty
```

- Adresář typu je množné číslo hodnoty `type`: `standards/`, `methodologies/`, `frameworks/`,
  `approaches/`, `techniques/`, `tools/`. V cestě není mezivrstva skupin; skupina uvnitř typu je
  pole `category`.
- `id` je název adresáře a je jedinečné v celém katalogu.
- Každý modul má vlastní sémantickou verzi `version`, nezávislou na kitu. Změna významu modulu je
  nová hlavní verze.
- Volitelný adresář vzniká jen s obsahem: žádné prázdné adresáře.

### Manifest

Strukturu určuje kontrakt [bok-module](../contracts/bok-module.schema.json). Pole, podle kterých
agent modul vybírá:

| Pole | Význam |
| ---- | ------ |
| `type`, `category` | Kategorie z [tabulky výše](#kategorie) a skupina v ní, např. `risk-management` |
| `status` | `catalogued` — jen manifest; `documented` — s `instructions.md` |
| `summary` | Co položka je, vlastními slovy kitu |
| `applicablePhases` | Fáze projektu, ve kterých modul pomáhá, viz [Fáze](#fáze) |
| `approachGroups` | Skupiny [přehledu podle přístupu k řízení](#přehled-podle-přístupu-k-řízení) |
| `compatibleWith` | Moduly, se kterými se dobře kombinuje |
| `artifacts` | Projektové artefakty, kam jde jeho výstup, např. `risks.md` |
| `kitReferences` | Soubory kitu, na které odkazuje místo opakování |
| `source`, `license`, `access` | Vlastník zdroje, druh licence, jak zdroj legálně získat |

`license.kind` je jedna z hodnot `general-practice` (žádný text ji nevlastní), `open` (otevřená
licence), `free-access` (volně ke čtení, všechna práva vyhrazena) a `paid` (koupě nebo členství).

### Instrukce

`instructions.md` dokumentovaného modulu má jeden nadpis H1 s názvem modulu a tyto sekce v tomto
pořadí: *Purpose*, *Use when*, *Do not use when*, *Inputs*, *Steps*, *Outputs*, *Checks*,
*Source*. Kroky jmenují projektové artefakty, které modul čte a zapisuje (`project.md`,
`spec.md`, `gantt.md`, `risks.md`, `decisions.md`).

### Fáze

`applicablePhases` a `kitPhase` v životním cyklu profilu používají jeden slovník:

| Fáze | Význam |
| ---- | ------ |
| `initiation` | Charter, mandát, řízení |
| `discovery` | Pochopení problému, uživatelů a dat; ověření předpokladů |
| `planning` | Rozsah, harmonogram, rozpočet, priority |
| `execution` | Dodávka výsledku |
| `monitoring` | Měření postupu a výkonu, řízení změn |
| `closing` | Převzetí, předání, poučení |

## Hledání modulu

Agent (nebo člověk) vybírá moduly v tomto pořadí:

1. Moduly profilu projektu jmenovaného v Charteru (`project_profile`) pro aktuální fázi jeho
   `lifecycle.json`.
2. Jinak moduly, jejichž `applicablePhases` obsahuje aktuální fázi a jejichž `category` odpovídá
   činnosti, např. `risk-management` pro identifikaci rizik.
3. Přednost mají moduly `documented`; u modulu `catalogued` uvede jeho `summary` a `access` a
   zdroj nereprodukuje.
4. Slova uživatele porovná s `id`, `name` a `aliases`.

## Vztah k ostatním částem kitu

| Část | Vztah |
| ---- | ----- |
| [Principy](../principles/README.cs.md) | Princip je způsob práce, ke kterému se projekt zaváže; modul, který je zároveň principem (Copy & Adapt), na něj jen odkazuje přes `kitReferences` |
| [Profily projektů](../project-profiles/README.cs.md) | Skládají moduly podle `id`; jejich obsah nikdy nekopírují |
| [Agenti](../agents) | PM agent a analytik rizik najdou a použijí moduly profilu |
| [Šablony](../templates) | Výstup modulu jde do projektových artefaktů, např. Pre-mortem do `risks.md` |
| [Profily organizací](../profiles) | Přizpůsobení kitu jedné organizaci; nejde o skládání modulů |

## Katalog

Tabulky katalogu jsou jen v [anglické verzi](README.md#catalogue): názvy modulů a jejich shrnutí
jsou anglicky a test je kontroluje proti manifestům.

## Přehled podle přístupu k řízení

Druhý pohled na tytéž moduly, odvozený z `approachGroups`: skupina *agilní* (`agile`) a skupina
*inovativní a experimentální přístupy* (`innovative`). Tabulky jsou v
[anglické verzi](README.md#overview-by-management-approach). Modul patří do skupiny podle svého
manifestu; druhá kopie obsahu neexistuje.

## Přidání modulu

1. Vytvořte `<adresář typu>/<id>/manifest.json` se `status: catalogued` a verzí `0.1.0`.
2. Napište `summary` vlastními slovy a vyplňte `source`, `license` a `access`.
3. Přidejte jeho řádek do katalogu v anglické verzi a do přehledu pro každou z jeho
   `approachGroups`.
4. Pro zdokumentování napište `instructions.md` se sekcemi výše, změňte `status` na
   `documented` a zvyšte verzi.
5. Spusťte `uv run pytest`.
