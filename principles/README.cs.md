---
language: cs
translation_of: README.md
authoritative: false
precedence: "Anglická verze README.md má přednost; při jakémkoli rozporu platí ona."
---

# Projektové principy

> Překlad pro pohodlí čtenáře. **Přednost má [anglická verze](README.md).**

Princip je způsob práce, ke kterému se projekt zaváže, zapsaný tak, aby se jím lidé mohli řídit
a AI agent ho mohl kontrolovat. „Používejme, co funguje" je přání; [Copy & Adapt](copy-and-adapt.cs.md)
říká, v jakých krocích, s jakým výsledkem a jak se pozná, že se tak nestalo.

Jde o principy **projektů** a vybírají se jednotlivě. *Základní principy* v [README](../README.cs.md)
popisují kit samotný a platí vždy.

## Katalog

| Princip | Stav | Jednou větou |
| ------- | ---- | ------------ |
| [Copy & Adapt](copy-and-adapt.cs.md) | draft | Vyjdi z řešení, které už funguje, změň jen to, co se lišit musí, a výsledek předej dál |
| [AI-Dominant Project](ai-dominant.cs.md) | draft | Dodávku AI řiď podle důkazů o její kvalitě, od dohodnutého měřítka až po provoz |

## Čím se liší od ostatních částí kitu

| Část | Na co odpovídá |
| ---- | -------------- |
| **Princip** | Jak chceme postupovat a jak to poznáme |
| [Workflow](../workflows) | Jaké kroky má jedna činnost |
| [Instrukce (`MI-XNNN`)](../templates/methodology/instruction-registry.md) | Které jednotlivé pravidlo musí dokument splnit |
| [Rozhodnutí (`D-NNN`)](../templates/decisions/decision-log.md) | Co rozhodl tento projekt |

## Použití principu v projektu

1. **Výběr.** Řekněte o něj při zakládání projektu, viz [Jak si o principy říct](#jak-si-o-principy-říct),
   nebo přidejte jeho identifikátor do pole `principles` v Charteru a v jeho části *Principles*
   uveďte, proč byl vybrán. Stačí jeden až tři; princip, který nikdo nekontroluje, jen přidává text.
2. **Záznam.** Veďte záznam, který princip předepisuje, v `principles/<id>.md` v adresáři projektu
   (`artifact_directory`).
3. **Kontrola.** Projděte *Kontroly* principu v okamžicích, které uvádí, nejpozději před každým
   milníkem.
4. **Přiznaná odchylka.** Krok je možné vynechat, pokud je to zapsané v decision logu. Mlčky
   vynechaný krok je nález.
5. **Zpětná vazba.** Na konci zapište, co fungovalo, a navrhněte změnu samotného principu.

## Jak si o principy říct

O principy se při zakládání projektu žádá běžnými slovy v jakémkoli jazyce:

```text
/specpm.init Zpracování faktur pro Acme. Chci AI projekt a Copy & Adapt,
protože podobný už byl realizovaný zde: ../acme-contracts-2025
```

Agent

1. přiřadí slova k principům podle `id`, `name`, `aliases` a významu a řekne, které pochopil,
   včetně důvodu, který zadavatel uvedl,
2. zapíše je do Charteru: identifikátory do `principles`, důvody do části *Principles*,
3. založí záznam každého principu v `principles/` podle jeho šablony *Záznam* a vyplní, co už je
   známo, například uvedený projekt jako prvního kandidáta kroku *Identifikace*,
4. uvedený projekt si přečte, pokud může, a vypíše, co otevřít nešlo,
5. při více principech postupuje podle jejich části *Kombinace*.

```yaml
principles: [ai-dominant, copy-and-adapt]
```

Když dva principy žádají opak a žádná část *Kombinace* to neřeší, rozhodne projektový manažer
a rozhodnutí se zapíše do decision logu.

Princip nikdy nemá přednost před Charterem, smlouvou ani iniciační bránou.

## Co dělá AI agent

- Před plánováním si přečte principy uvedené v Charteru a jejich kroky promítne do plánu.
- Při každém review projde *Kontroly* a u každé uvede: splněno, nesplněno, nebo zatím nenastalo,
  vždy s důkazem.
- Princip, jehož *Kdy použít* na projekt sedí, navrhnout SMÍ. Sám ho přidat NESMÍ.
- Kontrolu NESMÍ označit za splněnou bez důkazu, který umí jmenovat.

## Jak princip napsat

Jeden soubor na princip, pojmenovaný `<id>.md`. Organizace má vlastní v
`profiles/<org>/principles/` ve stejném formátu; se stejným identifikátorem nahrazuje ten zdejší.

| Část (v anglické verzi) | Obsah |
| ----------------------- | ----- |
| Prohlášení (*Statement*) | Princip jednou nebo dvěma větami, bez podmínek |
| Proč (*Why*) | Co se bez něj pokazí |
| Kdy použít / Kdy nepoužít (*Use when* / *Do not use when*) | Podmínky, na které se dá odpovědět ano nebo ne |
| Kroky (*Steps*) | U každého: cíl, co udělat, výsledek a brána k dalšímu kroku |
| Kontroly (*Checks*) | Otázky s důkazem, který odpověď dokládá |
| Způsoby selhání (*Failure modes*) | Jak princip selže, ačkoli vypadá dodržený |
| Kombinace (*Combination*) | Nepovinné: jak postupovat společně s jiným principem |
| Záznam (*Record*) | Šablona toho, co projekt vede |

Frontmatter: `id`, `name`, `aliases` (jiná slova, která pro princip lidé používají), `status`,
`updated`. Stav je `draft` (ladí se a SMÍ se kdykoli změnit), `active` (osvědčil se nejméně v jednom
dokončeném projektu) nebo `retired` (nahrazený, ponechaný kvůli starším projektům).

Český překlad je nepovinný a jmenuje se `<id>.cs.md`. Frontmatter má `translation_of`,
`authoritative: false` a v poli `translated` hodnotu `updated` anglické verze, které odpovídá.
Agenti pracují s anglickou verzí.
