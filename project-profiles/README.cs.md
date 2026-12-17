---
language: cs
translation_of: README.md
authoritative: false
precedence: "Anglická verze README.md má přednost; při jakémkoli rozporu platí ona."
---

# Profily projektů

> Překlad pro pohodlí čtenáře. **Přednost má [anglická verze](README.md).**

Profil projektu skládá kombinaci standardů, metodik, frameworků, přístupů a technik, kterou určitý
druh projektu používá. Moduly [znalostní báze](../body-of-knowledge/README.cs.md) jmenuje podle
identifikátoru a jejich obsah nikdy nekopíruje: kompozice místo dědičnosti. Projekt není vázán na
jednu metodiku; AI projekt může kombinovat například ISO 21502, PRINCE2, CRISP-DM, Stage-Gate,
Scrum, Lean Startup a techniky RACI, Pre-mortem, WBS a MoSCoW.

## Katalog

| Profil | Verze | Jednou větou |
| ------ | ----- | ------------ |
| [AI Innovation Project](ai-innovation/README.md) | 1.0.0 | Nový AI nebo datový produkt s nejistou hodnotou: rozhodovací brány, experimenty a životní cyklus datové vědy ve sprintech |

## Profil projektu a profil organizace

Kit má dva druhy profilů. Leží v různých adresářích a nikdy se neslučují.

| | Profil projektu | Profil organizace |
| --- | --------------- | ----------------- |
| Adresář | `project-profiles/<id>/` | [`profiles/<org>/`](../profiles) |
| Odpovídá | Které metody tento druh projektu kombinuje? | Jak si tato organizace kit přizpůsobuje? |
| Volba | Pro projekt, v poli Charteru `project_profile` | Podle organizace vývojáře, nejvýš jeden |
| Obsahuje | Identifikátory modulů, životní cyklus a brány | Identitu, vlastní principy, další otázky iniciace |

## Struktura

```text
project-profiles/<id>/
  manifest.json    POVINNÝ — složené moduly; kontrakt: contracts/project-profile.schema.json
  README.md        POVINNÝ — kdy profil zvolit a role každého modulu
  lifecycle.json   volitelný — fáze a rozhodovací brány; kontrakt: contracts/project-profile-lifecycle.schema.json
```

Jiný soubor není dovolen, dokud nemá vlastní kontrakt. Řízení (governance) a role zatím nejsou
součástí profilu: role projektu jmenuje jeho Charter a jejich přiřazení je výstupem techniky
[RACI](../body-of-knowledge/techniques/raci/instructions.md).

### manifest.json

- `id` je název adresáře; `version` je sémantická a nezávislá na kitu.
- `standards`, `methodologies`, `frameworks`, `approaches`, `techniques` a `tools` vyjmenovávají
  identifikátory modulů. Každý musí ve znalostní bázi existovat s odpovídajícím `type`.
- `principles` vyjmenovává [projektové principy](../principles/README.cs.md), které profil
  navrhuje do Charteru.

### lifecycle.json

- `phases` v pořadí, ve kterém probíhají. Každá fáze má `kitPhase` ze
  [slovníku fází](../body-of-knowledge/README.cs.md#fáze) a vyjmenovává moduly profilu, které
  používá.
- `gates` uzavírají fázi (`after`). Každá jmenuje roli, která rozhoduje (`decidedBy`, role
  z Charteru, např. `sponsor`), kritéria a povolená rozhodnutí: `go`, `kill`, `hold`,
  `recycle`. Rozhodnutí brány se zapisuje do `decisions.md`.

## Použití profilu v projektu

1. **Volba.** Jmenujte profil v Charteru: `project_profile: <id>`. Jeden profil na projekt.
2. **Čtení.** Agent přečte `manifest.json`, `lifecycle.json` a `instructions.md` dokumentovaných
   modulů; u katalogizovaného modulu uvede jeho `summary` a `access` a zdroj nereprodukuje.
3. **Plán.** Brány životního cyklu se stanou milníky v `gantt.md`.
4. **Otevřené přizpůsobení.** Vynechat modul nebo bránu profilu je dovoleno se záznamem v
   `decisions.md`.

## Přidání profilu

1. Vytvořte `project-profiles/<id>/manifest.json` a `README.md`; `lifecycle.json` přidejte, když
   má profil vlastní fáze nebo brány.
2. Přidejte řádek do [katalogu](#katalog).
3. Spusťte `uv run pytest`: ověří soubory proti kontraktům a selže na odkazu na modul, který
   neexistuje.
