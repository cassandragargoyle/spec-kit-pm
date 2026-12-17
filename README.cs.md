# spec-kit-pm

> **Překlad:** Tento dokument je český překlad pro pohodlí čtenáře.
> **Zdrojem pravdy je [README.md](README.md) (anglicky)** — při jakémkoli
> rozporu platí anglická verze. Veškerý perzistentní obsah kitu je dle
> konvencí anglicky; tento soubor je výjimka určená jen ke čtení.

**AI-nativní specifikační sada pro řízení projektů — definice kontextu, rozhodnutí, workflow a validace v moderních projektech.**

> **Součást [Portunixu](https://github.com/cassandragargoyle/portunix), použitelná i bez něj.** Tento repozitář obsahuje šablony, datové kontrakty, instrukce pro agenty a workflow. Nainstalujete je pomocí CLI `specpm` z tohoto repozitáře, nebo příkazem `portunix specpm`, pokud Portunix používáte — viz [Začínáme](#1-instalace-kitu-a-založení-projektu). Jednotlivé šablony podporují volitelné [referenční skripty](scripts/README.md).
>
> **Stav:** raná fáze. Struktura repozitáře (templates, agents, workflows, profiles, examples) existuje jako kostra — konkrétní šablony a prompty agentů se teprve doplňují. Viz [Roadmapa](#roadmapa).

---

## Přehled

**spec-kit-pm** je lehký, rozšiřitelný framework pro řízení projektů pomocí **strukturovaných specifikací místo ad-hoc správy úkolů**.

Je navržen pro éru AI, kde:

* AI generuje plány, úkoly a kód
* Lidé se soustředí na **kontext, rozhodnutí a validaci**
* Projekty řídí **specifikace, ne tikety**

Podporuje i projekty řízené osvědčeným způsobem, tedy s charterem, task boardem a zápisy z porad, a umožňuje jim [přecházet na specifikace postupně](#už-vedete-projekt-klasickým-způsobem).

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

Nevíte, co si pod Charterem představit? Podívejte se, [co je Project Charter](docs/project-charter.cs.md), s obrázkem a příkladem.

Nejde o myšlenku jen pro software. Mimo software bylo projektové řízení
vždy dokumentově řízené: smlouvy, chartery a výkazy výměr byly závazným
zdrojem, ze kterého se plány odvozovaly — project charter a iniciační
dokumentace etablovaných metodik. „Tikety na prvním místě" jsou nedávný
import ze softwarové kultury a jejich známý problém je board, který se postupně
utrhne od smlouvy. Pro dodávky hardwaru a služeb je tedy spec-driven PM návratem
k této tradici s jednou změnou: AI udržuje odvozené artefakty konzistentní
se specifikací. Pozor ale na hranici — u ne-softwarových projektů
„vykonatelná" znamená, že specifikace generuje *řídicí* artefakty;
dodávka samotná zůstává fyzickou prací, kterou validují lidé
akceptačními protokoly.

---

## Už vedete projekt klasickým způsobem?

Abyste mohli začít, nemusíte měnit způsob řízení. Chartery, specifikace,
task boardy a zápisy z porad se osvědčily po desetiletí a kit je podporuje
tak, jak jsou. Board i porady si nechte, kit přidejte vedle nich a dál
postupujte, až když se další krok vyplatí:

| Stupeň | Co je rozhodující | Co získáte |
| ------ | ----------------- | ---------- |
| 1. `anchored` (ukotvený) | Váš task board | Potvrzený mandát, použitelné zápisy, evidované zdroje |
| 2. `traceable` (dohledatelný) | Váš task board | U každého otevřeného úkolu a rozhodnutí je znám důvod |
| 3. `spec-led` (vedený specifikací) | Specifikace | Změny začínají na jednom místě, AI navrhuje úpravy boardu |
| 4. `spec-driven` (řízený specifikací) | Specifikace | Plán, rizika a reporty se generují |

* **Nic se nezastavuje a nic se hromadně nemigruje.** Charter vznikne ze
  smlouvy, kterou už máte.
* **Zůstat můžete na kterémkoli stupni.** Pro dodávku hardwaru nebo služeb
  je často správným cílem `traceable`.

Celý postup je v dokumentu [Gradual adoption](workflows/gradual-adoption.md), k němu patří šablony [zápisu z porady](templates/meetings/minutes.md) a [task boardu](templates/tasks/task-board.md).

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

  * [Project Charter](templates/project/charter.md) a [projektová specifikace](templates/project/specification.md)
  * Roadmapa
  * Registr rizik
  * [Decision log](templates/decisions/decision-log.md) (ve stylu ADR)
  * Zápis z porady
  * Konvence pro task board — pro nástroj, který už používáte
  * Registr zdrojů — trvalé kódy dokumentů, o které se rozhodnutí opírají
  * Registr instrukcí — trvalé identifikátory pravidel metodik
  * KPI / metriky úspěchu

* **[Projektové principy](principles/README.cs.md)**

  * Způsoby práce, ke kterým se projekt zaváže, s kroky, kontrolami a záznamem
  * [Copy & Adapt](principles/copy-and-adapt.cs.md) (koncept) — Identifikace → Převzetí → Přizpůsobení → Ověření → Standardizace
  * [AI-Dominant Project](principles/ai-dominant.cs.md) (koncept) — Vymezení → Data → Průkaz → Vybudování → Zavedení → Provoz
  * Při zakládání projektu o ně stačí říct běžnou větou: *„chci AI projekt a Copy & Adapt, protože podobný už byl realizován v …“*

* **[Znalostní báze](body-of-knowledge/README.cs.md) a [profily projektů](project-profiles/README.cs.md)**

  * Katalog standardů, metodik, frameworků, přístupů a technik projektového řízení, jeden modul na položku se strojově čitelným manifestem
  * Jen vlastní stručné popisy: licencované zdroje (ISO, PRINCE2, PMBOK, …) jsou jmenovány s licencí a způsobem získání, nikdy kopírovány
  * Profily projektů skládají moduly podle identifikátoru — např. [AI Innovation Project](project-profiles/ai-innovation/README.md): ISO 21502 + PRINCE2 + CRISP-DM + Stage-Gate + Scrum + Lean Startup + RACI, Pre-mortem, WBS, MoSCoW

* **Instrukce pro AI agenty**

  * PM agent
  * Reviewer agent
  * Agent pro analýzu rizik
  * Reportovací agent

* **Workflow**

  * Specifikace → Plán → Exekuce → Validace
  * Postupný přechod pro už běžící projekty
  * AI-asistované generování úkolů
  * Průběžné reportování

* **Datové kontrakty**

  * [JSON schémata](contracts/README.md) souborů, které si předávají agenti, skripty a Portunix

* **Referenční skripty (volitelné)**

  * [Nástroje](scripts/README.md) pro zdroje, korespondenci a pravidla metodik

* **Profily organizací (volitelné)**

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
    meetings/
    tasks/
    sources/
    methodology/
  principles/
  body-of-knowledge/
  project-profiles/
  contracts/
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
  scripts/
    python/
  src/
    specify_cli/
  tests/
  docs/
    adr/
```

---

## Začínáme

### 1. Instalace kitu a založení projektu

Jsou dvě možnosti. Pro jeden projekt si vyberte jednu a nekombinujte je.

| | Varianta A: `specpm` | Varianta B: `portunix specpm` |
| --- | -------------------- | ----------------------------- |
| Pro koho | Pro každého | Pro uživatele [Portunixu](https://github.com/cassandragargoyle/portunix): nic dalšího se neinstaluje |
| Vyžaduje | Python 3.11+, [uv](https://docs.astral.sh/uv/) | Portunix |
| Agenti | Claude Code, GitHub Copilot, Gemini CLI | Claude Code |
| Kit se zkopíruje do | `.pm-spec/` | `.specpm/` |
| První příkaz v agentovi | `/specpm-init` (Copilot `/specpm.init`, Gemini `/specpm:init`) | `/specpm.init` |

#### Varianta A: `specpm` (obecná)

```bash
uv tool install specpm-cli
specpm init my-project --integration claude
cd my-project
```

> **Na tomto se ještě pracuje:** `specpm-cli` zatím není zveřejněné na PyPI, takže první příkaz prozatím nefunguje. Do té doby instalujte z GitHubu: `uv tool install specpm-cli --from git+https://github.com/CassandraGargoyle/spec-kit-pm.git`

Pro Copilot nebo Gemini použijte `--integration copilot` nebo `--integration gemini`. `specpm check` ukáže, co je k dispozici.

#### Varianta B: `portunix specpm` (pro uživatele Portunixu)

```bash
portunix specpm init my-project --integration claude
cd my-project
```

Navíc připraví prázdný návrh Charteru v `specs/project/my-project/`. `portunix specpm check` ukáže stav projektu. Pokud Portunix ještě nemáte, postupujte podle [Quick Install](https://github.com/cassandragargoyle/portunix#quick-install).

#### Jak dál

V projektu spusťte svého agenta, zadejte první příkaz z tabulky a pokračujte [krokem 2](#2-iniciace-projektu-iniciační-brána).

Do existujícího repozitáře kit přidáte tak, že v něm místo `init my-project` spustíte `init .`. Varianta A existující soubory zachová, pokud nepřidáte `--force`. Varianta B nahradí existující příkazy `/specpm.*` v `.claude/commands/` a do `CLAUDE.md` připojí jeden řádek.

#### Zvláštní případy

* **Bez instalace (A):** `uvx --from git+https://github.com/CassandraGargoyle/spec-kit-pm.git specpm init my-project --integration claude`
* **Z checkoutu kitu (A):** `uv tool install --editable .` v jeho kořeni; změny ve zdrojovém kódu se projeví hned
* **Jako git submodule (A)**, pro připnutí a synchronizaci verze: `git submodule add https://github.com/CassandraGargoyle/spec-kit-pm.git .pm-spec`, pak `specpm init . --integration claude`; samotný submodul se nikdy nezmění
* **Offline (A):** balíček sestavte příkazem `uv build` a nainstalujte vzniklý wheel; obsahuje celý kit. Závislosti musí dodat váš interní index balíčků.
* **Offline nebo z forku (B):** `portunix specpm init my-project --integration claude --source <absolutní cesta ke kitu>`
* **Ručně:** zkopírujte `templates/`, `principles/`, `body-of-knowledge/`, `project-profiles/`, `contracts/`, `agents/`, `commands/` a `workflows/` do `.pm-spec/` a adaptér napište podle [`commands/README.md`](commands/README.md)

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

## Znalostní báze a profily projektů

Projekt nemusí jít podle jedné metodiky. [Znalostní báze](body-of-knowledge/README.cs.md) katalogizuje metody, ze kterých projekt vybírá; [profil projektu](project-profiles/README.cs.md) skládá kombinaci, kterou používá určitý druh projektu, a Charter ho jmenuje v `project_profile`. PM agent pak plánuje brány profilu a používá instrukce jeho modulů.

Kit nekopíruje licencované zdroje: modul popisuje svou položku vlastními slovy kitu a uvádí, kde a jak zdroj získat.

---

## Profily organizací (firemní customizace)

Profil organizace není profil projektu: přizpůsobuje kit jedné organizaci, kdežto profil projektu skládá metody pro jeden druh projektu.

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
Je to směr, ne vstupní podmínka: běžící projekt se k němu dostane
[po stupních](#už-vedete-projekt-klasickým-způsobem).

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

* [x] Šablony: projektová specifikace, decision log
* [ ] Šablony: registr rizik, KPI
* [ ] Úvodní instrukce AI agentů (PM, reviewer)
* [ ] Zveřejnit `specpm-cli` na PyPI
* [x] Subcommand `portunix specpm` v [Portunixu](https://github.com/cassandragargoyle/portunix) — akce `init` / `check` / `version`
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
