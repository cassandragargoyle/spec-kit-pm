---
id: copy-and-adapt
name: Copy & Adapt
language: cs
translation_of: copy-and-adapt.md
authoritative: false
precedence: "Anglická verze copy-and-adapt.md má přednost; při jakémkoli rozporu platí ona."
translated: 2026-12-17
---

# Copy & Adapt (Převezmi a přizpůsob)

> Překlad pro pohodlí čtenáře. **Přednost má [anglická verze](copy-and-adapt.md).**

## Prohlášení

Vyjdi z řešení, které prokazatelně funguje, převezmi ho jako celek, změň jen to, co se lišit musí,
prokaž, že funguje i tady, a zanech vzor pro další projekt.

## Proč

Projekty znovu řeší, co už vyřešené je, a opakují chyby, za které už někdo zaplatil. Stejně častý
je opačný neúspěch: řešení se převezme bez podmínek, díky kterým fungovalo.

## Kdy použít

- Srovnatelný problém už někdo vyřešil, v organizaci nebo jinde
- Jeho výsledky se dají ověřit, nejen odprezentovat
- Je dostupná dokumentace nebo lidé

## Kdy nepoužít

- Smyslem projektu je právě odlišnost od existujících řešení
- Nikdo neumí říct, proč původní řešení funguje
- Nelze získat právo řešení převzít

## Kroky

```text
Identifikace → Převzetí → Přizpůsobení → Ověření → Standardizace
     ▲                          │                       │
     └── nesedí, není důkaz ────┘                       └──→ vstup Identifikace v dalším projektu
```

### 1. Identifikace (*Identify*)

**Cíl:** vybrat řešení, ze kterého se vyjde, s důkazem, že funguje.

1. Nejdřív popište problém a očekávaný přínos, aby hledání neřídilo to, co je zrovna po ruce.
2. Najděte kandidáty: vlastní dokončené projekty a vzory, partneři, dodavatelé, veřejné reference.
3. Porovnejte je podle podobnosti problému, prokázaných výsledků, podobnosti podmínek (velikost,
   technologie, regulace, lidé), dostupnosti dokumentace a lidí a práva řešení převzít.
4. Zeptejte se lidí, kteří původní řešení provozují, co by dnes udělali jinak.

Když zadavatel předlohu rovnou uvede, je prvním kandidátem, ne výsledkem. Ověřte ji stejně;
hledání dalších se smí vynechat, pokud je zapsaný důvod.

**Výsledek:** jedna vybraná předloha s důvody, odmítnutí kandidáti, nebo zjištění, že žádná nesedí.

**Brána:** výsledek předlohy potvrzuje zdroj, ne jen prezentace jejího autora. Když nic nesedí,
princip zde končí zapsaným rozhodnutím.

### 2. Převzetí (*Copy*)

**Cíl:** převzít celek, včetně toho, co není vidět.

1. Ověřte právo převzít: licence, smlouva, mlčenlivost vůči původnímu zákazníkovi.
2. Převezměte architekturu, procesy, dokumentaci a zkušenosti, včetně známých problémů, opuštěných
   variant a skutečných nákladů.
3. Sepište převzaté části a u každé důvod, proč v předloze je.
4. Odstraňte jména, data a tajemství původního zákazníka.

**Výsledek:** soupis toho, co bylo převzato, s verzí předlohy.

**Brána:** u každé části umí někdo říct, proč tam je. Zatím se nic nevylepšovalo.

### 3. Přizpůsobení (*Adapt*)

**Cíl:** změnit co nejméně a vědět proč.

1. Porovnejte podmínky předlohy se zdejšími: organizace, rizika, požadavky, legislativa, stávající
   systémy, schopnosti lidí.
2. U každé části určete jeden verdikt: **ponechat**, **změnit**, **vypustit**, nebo **přidat**.
3. Každou změnu, vypuštění a přidání zdůvodněte požadavkem, rizikem nebo omezením. „Jsme zvyklí na
   něco jiného" není důvod.
4. Posuďte, co změna naruší: která zkušenost z předlohy tím přestává platit.

**Výsledek:** seznam rozdílů promítnutý do specifikace a registru rizik.

**Brána:** každý rozdíl má důvod. Když se mění většina částí, vraťte se k *Identifikaci*: jde
o nové řešení a má se tak i plánovat.

### 4. Ověření (*Validate*)

**Cíl:** prokázat, že to funguje tady, ne že to fungovalo tam.

1. Stanovte KPI a jejich výchozí hodnoty **před** nasazením; cíle odvoďte ze skutečných výsledků předlohy.
2. Ověřujte nejdřív v malém: nejprve funkčnost, potom přínos.
3. Nejvíc zkoušejte změněné a přidané části. Ty předloha nijak nedokládá.
4. Porovnejte výsledek s předlohou a vysvětlete odchylky, i ty k lepšímu.

**Výsledek:** naměřené hodnoty proti cílům a verdikt: standardizovat, upravit, nebo zastavit.

**Brána:** KPI jsou splněné, nebo odpovědná osoba odchylku přijala v decision logu.

### 5. Standardizace (*Standardize*)

**Cíl:** aby byl další projekt levnější než tento.

1. Oddělte obecné od toho, co platí jen pro tento projekt.
2. Napište vzor: problém, podmínky použití, řešení, co přizpůsobit, známá úskalí, dosažené výsledky,
   kontaktní osoba.
3. Dejte mu vlastníka a místo, kde ho najde příští *Identifikace*.
4. Pošlete zjištění zpět vlastníkovi předlohy.

**Výsledek:** opakovatelný vzor s vlastníkem.

**Brána:** někdo mimo projekt ze vzoru pozná, zda se pro něj hodí.

## Kontroly

| # | Kdy | Otázka | Důkaz |
| --- | --- | ------ | ----- |
| 1 | Před plánováním | Zvažoval se víc než jeden kandidát, nebo je uvedeno, proč ne? | Kandidáti v záznamu |
| 2 | Před plánováním | Je výsledek předlohy ověřený nezávisle na jejím autorovi? | Kód zdroje `S-…` |
| 3 | Před plánováním | Máme právo řešení převzít? | Licence, smlouva nebo souhlas |
| 4 | Před realizací | Má každý rozdíl důvod? | `REQ-…`, riziko nebo `D-…` v záznamu |
| 5 | Před nasazením | Jsou známé výchozí hodnoty KPI? | Hodnoty s datem |
| 6 | Před akceptací | Vyzkoušely se změněné části tady? | Akceptační protokol |
| 7 | Před uzavřením | Existuje vzor s vlastníkem? | Odkaz na vzor |

## Způsoby selhání

| Vypadá to jako | Ve skutečnosti je to |
| -------------- | -------------------- |
| „Převzali jsme to z projektu X" | Převzaly se jen dokumenty, ne zkušenosti; přijdou stejné chyby |
| Převzetí úspěšného příběhu | Výsledek nikdo neověřil, nebo stál na jednom člověku či zvláštní podmínce |
| Sto drobných úprav | Nové řešení s náklady obou přístupů |
| „Funguje to tam, takže to funguje" | *Ověření* se vynechalo |
| Vzor je dokumentace projektu s novým názvem | Nikdo nerozezná obecné od specifického |
| Převzetí z projektu zákazníka | Porušení mlčenlivosti |

## Kombinace

S principem [AI-Dominant Project](ai-dominant.cs.md#s-principem-copy--adapt): řešení se přebírá,
jeho naměřená kvalita ne.

## Záznam

Vede se v `principles/copy-and-adapt.md` v adresáři projektu (`artifact_directory`). Pro založení
použijte anglickou šablonu, zde je její překlad:

```markdown
# Copy & Adapt — <project-id>

## 1. Identifikace

Problém a očekávaný přínos: <…>

| Kandidát | Podobnost | Prokázaný výsledek | Právo převzít | Verdikt |
| -------- | --------- | ------------------ | ------------- | ------- |
| <Projekt nebo řešení> | <…> | <Hodnota, S-D-001> | <Opora> | vybrán |
| <…> | <…> | <…> | <…> | odmítnut: <důvod> |

## 2. Převzetí

Předloha: <název, verze, datum>, kontakt <Jméno>

## 3. Přizpůsobení

| Část | Účel v předloze | Verdikt | Důvod | Dopad |
| ---- | --------------- | ------- | ----- | ----- |
| <Architektura / proces / dokument> | <…> | ponechat | — | — |
| <…> | <…> | změnit | <REQ-003 / D-004> | <Co se musí prokázat znovu> |

## 4. Ověření

| KPI | Předloha | Tady předtím | Cíl | Tady potom |
| --- | -------- | ------------ | --- | ---------- |
| <…> | <…> | <Hodnota, datum> | <…> | <Hodnota, datum> |

Verdikt: <standardizovat / upravit / zastavit>, rozhodnuto v <D-NNN>

## 5. Standardizace

- **Vzor:** <odkaz>
- **Vlastník:** <Jméno>
- **Vráceno vlastníkovi předlohy:** <co, kdy>
```
