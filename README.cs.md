# spec-kit-pm

> **Překlad:** Tento dokument je český překlad pro pohodlí čtenáře.
> **Zdrojem pravdy je [README.md](README.md) (anglicky)** — při jakémkoli
> rozporu platí anglická verze. Veškerý perzistentní obsah kitu je dle
> konvencí anglicky; tento soubor je výjimka určená jen ke čtení.

**AI-nativní specifikační sada pro řízení projektů — definice kontextu, rozhodnutí, workflow a validace v moderních projektech.**

> **Součást [Portunixu](https://github.com/cassandragargoyle/portunix).** Kit konzumuje subcommand `portunix specpm` — spustitelná vrstva (`portunix specpm init`, `portunix specpm check`, …) žije v repozitáři Portunix; tento repozitář je zdrojem šablon, instrukcí pro agenty a workflow, které subcommand používá.
>
> **Stav:** raná fáze. Struktura repozitáře (templates, agents, workflows, profiles, examples) existuje jako kostra — konkrétní šablony a prompty agentů se teprve doplňují. Viz [Roadmapa](#roadmapa).

---

## Přehled

**spec-kit-pm** je lehký, rozšiřitelný framework pro řízení projektů pomocí **strukturovaných specifikací místo ad-hoc správy úkolů**.

Je navržen pro éru AI, kde:

* AI generuje plány, úkoly a kód
* Lidé se soustředí na **kontext, rozhodnutí a validaci**
* Projekty řídí **specifikace, ne tikety**

---

## Co je řízení projektů pomocí specifikací?

Spec-Driven Project Management obrací zavedený pořádek tradičního
projektového řízení. Po desetiletí kraloval task board — chartery,
specifikace a zápisy z porad byly lešení, které jsme postavili a odložili,
jakmile byly sepsány tikety. Řízení pomocí specifikací to mění:
**specifikace se stává vykonatelnou**. Project Charter, projektová
specifikace a decision log přímo generují plán, registr rizik, KPI
a stavové reporty — místo aby je pouze informovaly.

Dělba práce je explicitní:

* **AI agenti** čtou specifikace a vytvářejí odvozené artefakty — plány
  (Gantt), registry rizik, reporty, review — a udržují je konzistentní,
  jak se specifikace vyvíjí.
* **Lidé** vlastní to, co si AI nesmí vymýšlet: kontext (proč projekt
  existuje), rozhodnutí (jaké kompromisy jsou přijatelné) a validaci
  (zda je výsledek skutečně správně).

Když se realita změní, aktualizujete specifikaci — ne stovku tiketů —
a odvozené artefakty se přegenerují. Iniciační brána Charteru drží celý
řetězec ukotvený ke skutečnému mandátu: bez specifikace není plán.

Nejde o myšlenku jen pro software. Mimo software bylo projektové řízení
vždy dokumentově řízené: smlouvy, chartery a výkazy výměr byly závazným
zdrojem, ze kterého se plány odvozovaly — project charter a iniciační
dokumentace etablovaných metodik. „Tikety na prvním místě" jsou nedávný
import ze softwarové
kultury a jejich známý problém je board, který se postupně utrhne od
smlouvy. Pro dodávky hardwaru a služeb je tedy spec-driven PM návratem
k této tradici s jednou změnou: AI udržuje odvozené artefakty konzistentní
se specifikací. Pozor ale na hranici — u ne-softwarových projektů
„vykonatelná" znamená, že specifikace generuje *řídicí* artefakty;
dodávka samotná zůstává fyzickou prací, kterou validují lidé
akceptačními protokoly.

---

## Základní principy

* **Kontext nad úkoly**
  Definujte *proč* a *co*, nejen *co udělat*

* **Exekuce řízená specifikací**
  Každý projektový artefakt vychází ze strukturované specifikace

* **AI-first workflow**
  AI agenti generují plány, souhrny, rizika a validaci

* **Dohledatelnost rozhodnutí**
  Všechna klíčová rozhodnutí jsou zaznamenaná a auditovatelná

* **Asynchronní spolupráce**
  Minimum porad, maximum srozumitelnosti

---

## Co kit obsahuje

* **Šablony**

  * Projektová specifikace
  * Roadmapa
  * Registr rizik
  * Decision log (ve stylu ADR)
  * KPI / metriky úspěchu

* **Instrukce pro AI agenty**

  * PM agent
  * Reviewer agent
  * Agent pro analýzu rizik
  * Reportovací agent

* **Workflow**

  * Specifikace → Plán → Exekuce → Validace
  * AI-asistované generování úkolů
  * Průběžné reportování

* **Profily (volitelné)**

  * Firemní customizace
  * Oborová rozšíření

---

## Struktura repozitáře

```text
spec-kit-pm/
  templates/
    project/
    roadmap/
    risks/
    decisions/
    kpi/
  agents/
    pm.md
    reviewer.md
    risk-analyst.md
    reporter.md
  workflows/
    spec-to-plan.md
    execution-loop.md
  profiles/
    example-company/
  examples/
```

---

## Začínáme

### 1. Instalace Portunixu (který přináší `specpm`)

> **Stav:** subcommand `portunix specpm` je **plánovaný** — viz [Roadmapa](#roadmapa). Příkazy v této sekci jsou **specifikované UX**, které bude fungovat po jeho vydání. Do té doby použijte *Variantu 2: Ruční instalace* níže.
>
> **Důležité:** samostatná binárka `specpm` neexistuje. PM tooling je dodáván výhradně jako subcommand Portunixu. Šablony, instrukce agentů a workflow žijí v tomto repozitáři; spustitelná vrstva v [Portunixu](https://github.com/cassandragargoyle/portunix).

#### Varianta 1: Instalace Portunixu (doporučeno)

Nainstalujte Portunix z oficiálních release artefaktů (aktuální verze, podporované platformy a offline/air-gapped postup viz [Portunix Quick Install](https://github.com/cassandragargoyle/portunix#quick-install)). Po instalaci je `portunix specpm` k dispozici okamžitě.

Ověření:

```bash
portunix version
portunix specpm version
```

Použití:

```bash
# Vytvoření nového projektu
portunix specpm init <NAZEV_PROJEKTU>

# Nebo inicializace v existujícím repu
portunix specpm init . --agent claude
# nebo
portunix specpm init --here --agent claude

# Kontrola detekovaných agentů a šablon
portunix specpm check
```

Upgrade probíhá upgradem samotného Portunixu.

#### Varianta 2: Ruční instalace (funguje dnes)

Dokud je subcommand `portunix specpm` ve vývoji, vendorujte kit přímo do svého repa a řiďte ho svým AI agentem:

```bash
# Jako git submodule (doporučeno — snadná synchronizace s upstreamem)
git submodule add https://github.com/CassandraGargoyle/spec-kit-pm.git .pm-spec

# Nebo mělký klon, pokud nechcete režii submodulu
git clone --depth 1 https://github.com/CassandraGargoyle/spec-kit-pm.git .pm-spec

# Nebo prostě zkopírujte adresáře templates/, agents/ a workflows/ do projektu
```

#### Varianta 3: Enterprise / air-gapped instalace

Pro prostředí bez přístupu k GitHub release artefaktům zrcadlete release bundle Portunixu interně a instalujte z něj — viz Portunix README. Samostatný air-gapped kanál pro kit neexistuje; s Portunixem přichází i `specpm`.

---

### 2. Iniciace projektu (iniciační brána)

Každý projekt MUSÍ projít **iniciační branou**, než vznikne jakýkoli plánovací artefakt. Brána produkuje [Project Charter](templates/project/charter.md) na `specs/project/<project-id>/project.md`, který zaznamenává source authority, jednoho jmenovitého Project Managera, sponzora a artifact directory.

Použijte **`/specpm.init`** pro draft Charteru dle [`templates/project/charter.md`](templates/project/charter.md). Agent tento krok odmítne přeskočit — viz [`agents/pm.md`](agents/pm.md) (preflight) a [workflow iniciace projektu](workflows/project-initiation.md).

```text
/specpm.init Initiate project from contract examples/contracts/smart-home-installation-contract.md. Project Manager: Jane Doe <jane@acme.example>. Sponsor: Acme VP of Operations.
```

**Snížení tření (volitelné):** Před iniciací vyplňte osobní blok *Identity* v `CLAUDE.local.md` (`Name`, `Email`, `Organisation`) a — pokud má vaše organizace kit customizovaný — per-org `profiles/<vase-org>/identity.yml`. Iniciační brána pak `authoring_party`, `project_manager` a (při načteném org profilu) `sponsor` navrhne automaticky místo doptávání. Viz [`CLAUDE.md`](CLAUDE.md) → *Per-developer Identity*. Soubor `CLAUDE.local.md` je gitignored — nikdy se necommituje.

Výsledek: `specs/project/<project-id>/project.md` se `status: active`. Teprve poté smí začít iterativní smyčka.

---

### 3. Definice projektového kontextu

Příkazem **`/specpm.spec`** nechte AI agenta navrhnout projektovou specifikaci — kontext, cíle, rozsah, omezení, kritéria úspěchu. Soustřeďte se na **proč** a **co**, ne na úkoly.

---

### 4. Generování plánu

Příkaz **`/specpm.plan`** převede specifikaci na akční plán — úkoly, milníky, závislosti, vlastníky.

---

### 5. Identifikace rizik a rozhodnutí

**`/specpm.risks`** vytvoří registr rizik, **`/specpm.decisions`** zaznamená architektonická / přístupová rozhodnutí ve stylu ADR.

---

### 6. Review

**`/specpm.review`** nechá reviewer agenta zkontrolovat Charter, specifikaci, plán a rizika z pohledu úplnosti, konzistence a nevyslovených předpokladů.

---

### 7. Reportování a iterace

**`/specpm.report`** generuje reporty pro stakeholdery, poté smyčka:

```text
[Iniciační brána]  →  Spec  →  AI plán  →  Exekuce  →  Validace  →  Aktualizace spec
                       ▲                                                  │
                       └──────────────────────────────────────────────────┘
```

`Iniciace` proběhne **jednou na projekt**; iterativní smyčka běží v rámci iniciovaného projektu mnohokrát.

---

## Profily (firemní customizace)

Kit lze rozšířit firemními profily:

```text
profiles/
  infinite-solution/
    terminology.md
    roles.md
    approval-process.md
    kpi-model.md
    ai-policy.md
```

Profily definují firemní terminologii, role a odpovědnosti, schvalovací workflow, KPI a pravidla užití AI.

---

## Upstream a fork model

Doporučené uspořádání:

```text
CassandraGargoyle/spec-kit-pm   # upstream (core)
InfiniteSolution/spec-kit-pm    # firemní fork
```

Udržování forku:

```bash
git remote add upstream https://github.com/CassandraGargoyle/spec-kit-pm.git
git fetch upstream
git rebase upstream/main
```

Po forku zkopírujte [`profiles/example-company/identity.yml`](profiles/example-company/identity.yml) do `profiles/<vase-org>/identity.yml` a vyplňte aliasy právních názvů, výchozí authoring party a výchozího sponzora. Inference PM agenta tento soubor čte (viz [`agents/pm.md`](agents/pm.md) → *Authoring-party inference*).

---

## Jak kit zapadá do AI projektů

Tradiční PM:

* správa úkolů
* ruční plánování
* porady

spec-kit-pm:

* definice kontextu
* AI-generované plány
* governance rozhodnutí

PM se stává **architektem kontextu a tím, kdo rozhoduje**

### Co bude s etablovanými metodikami projektového řízení?

**Zkompilují se, nezahodí.** Současné metodiky slepují dvě různé věci:

* **Governance invarianty** — mandát, jedna jmenovitá odpovědná osoba,
  rozsah, change control, vlastnictví rizik, akceptace. Ty vyrůstají ze
  smluvního práva, peněz a lidské odpovědnosti a AI je nemění: podpis na
  akceptačním protokolu ani ručení za rozpočet nelze delegovat na model.
  Charter a iniciační brána kitu jsou přesně tyto invarianty — klasický
  project charter ve strojově vymahatelné podobě.
* **Procesní mašinerie** — fáze, ceremonie, reportovací kadence,
  dokumenty-jako-úřadování. Tato vrstva existovala jen proto, že syntéza
  informací byla drahá: sestavit plán trvalo dny, status report půl dne.
  Když AI generuje plány, registry rizik a reporty za minuty, mašinerie
  ztrácí důvod existence — a s ní i PM jako továrna na dokumenty.

V praxi: baseline ustupuje kontinuálnímu replánování (plán se přegenerává
při každé změně specifikace; změnové řízení se smrskne na úpravu specu
plus záznam v decision logu), PM se posouvá od dispečera úkolů
k architektovi kontextu, rozhodovateli a validátorovi, a metodiky se
scvrknou na malou sadu vymahatelných bran — vše ostatní se generuje.

Jedna poctivá výhrada: fyzické dodávky (hardware, služby, stavby) drží
lidské tempo — dodavatelé, regulace, akceptace zákazníkem — takže tam
klasická vrstva přežije nejdéle. U čistě softwarových projektů, kde se
agentní stává i exekuce, se projektové řízení a vývoj slijí do jediné
smyčky: spec → generuj → validuj.

---

## Ukázkový workflow

```text
0. Iniciační brána — Charter schválen (jednou na projekt)
1. Definice projektové specifikace
2. AI generuje:
   - plán
   - rizika
   - úkoly
3. Tým exekuuje
4. AI reportuje postup
5. Aktualizace specifikace → zpět na 1
```

---

## Co kit není

* ❌ Nástroj na správu úkolů
* ❌ Náhrada Jiry / Azure DevOps
* ❌ Rigidní metodika

Je to **specifikační vrstva nad vašimi nástroji**.

---

## Roadmapa

* [ ] První sada šablon (projektová specifikace, decision log, registr rizik)
* [ ] Úvodní instrukce AI agentů (PM, reviewer)
* [ ] Subcommand `portunix specpm` v [Portunixu](https://github.com/cassandragargoyle/portunix) — akce `init` / `check` / `version`
* [ ] Balíčky slash commandů (`/specpm.spec`, `/specpm.plan`, `/specpm.risks`, `/specpm.review`, `/specpm.report`) pro Claude Code, Copilot a další agenty
* [ ] AI-nativní validační pipeline
* [ ] Integrace s [github/spec-kit](https://github.com/github/spec-kit) (vývojový společník)
* [ ] Multi-agentní orchestrace
* [ ] Integrace se Synapse

---

## Přispívání

Příspěvky vítány: nové šablony, vylepšené workflow, role AI agentů, příklady z praxe.

---

## Licence

[MIT](LICENSE) © 2026 CassandraGargoyle Team

---

## Vize

> Nahradit úkolově řízené projektové řízení **kontextově řízenou, AI-orchestrovanou exekucí**.
