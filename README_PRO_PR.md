# StudentFlow – UC diagram, podklady pro PR

**Výchozí stav:** `KulisciOsu/StudentFlow`, `main` k 7. 12. 2026, commit `a7993b11e036e3df3c3e599537f1fecf6b602d17`.

**GitHub StudentFlow nebyl upraven.** Všechny soubory jsou připravené lokálně pro vlastní branch a PR.

## Soubory pro PR

- `documents/INCEPTION/StudentFlow_UC.puml` – zdroj názvů, popisů a vazeb (PlantUML `@startdot` / Graphviz DOT).
- `documents/INCEPTION/StudentFlow_UC_light.svg` – světlá varianta.
- `documents/INCEPTION/StudentFlow_UC_dark.svg` – tmavá varianta.
- `scripts/generate_uc_svg.py` – lokální generátor přesně rozmístěných SVG; jen Python 3, bez externích knihoven.
- `documents/INCEPTION/USE_CASE.md` – **již existující soubor**, není v ZIP jako celý soubor. Aktualizuje se patchem `USE_CASE.patch` nebo ruční náhradou bloku z `USE_CASE_NOVY_BLOK.md`.

Soubory `README_PRO_PR.md`, `USE_CASE.patch` a `USE_CASE_NOVY_BLOK.md` slouží jen pro přípravu. Není nutné je commitovat.

## Postup ve VS Code / PowerShellu

1. Zajisti čistou pracovní kopii `StudentFlow` a založ vlastní větev z aktuálního `main`. Tato příprava nic sama neodesílá na GitHub.
2. Z tohoto balíčku překopíruj adresáře `documents/INCEPTION` (3 soubory) a `scripts` (1 soubor) do kořene repozitáře, se zachováním cest.
3. V kořeni repozitáře spusť (patch si dej do kořene):

```powershell
git apply --check .\USE_CASE.patch
git apply .\USE_CASE.patch
```

Pokud `git apply --check` ohlásí konflikt (například protože se od 7. 12. změnil diagram), **patch neaplikuj naslepo**. Otevři `documents/INCEPTION/USE_CASE.md` a nahraď pouze původní fenced blok `mermaid` blokem ze souboru `USE_CASE_NOVY_BLOK.md`. Zbytek dokumentace ponech beze změny.

4. Ověř v lokálním repozitáři:

```powershell
python scripts/generate_uc_svg.py
git diff --check
git diff -- documents/INCEPTION/USE_CASE.md
git status --short
```

5. Zkontroluj v náhledu `USE_CASE.md` na GitHubu v režimech Light i Dark. Správné přepínání se děje přes fragmenty `#gh-light-mode-only` a `#gh-dark-mode-only`, nikoli `<picture>` s `prefers-color-scheme`.
6. Po vlastním ověření lze změny commitnout a vytvořit PR standardně přes VS Code/GitHub. S tímto balíčkem se nic samo nepushuje.

## Oprávnění a kompatibilita

Diagram zachovává **14 UC, 3 aktéry, 20 aktér–UC vazeb a generalizaci Vedoucí → Člen**. Vizuální členění obsahuje tři skupiny: „Společné pro člena a vyučujícího“, „Společné pro člena a vedoucího“ a „Operace vedoucího týmu“; dědění rolí je zachováno.

Přepínání variant je podporované v GitHub Markdownu. V jiných prohlížečích Markdownu se mohou zobrazit obě SVG, protože přípony URL nejsou všeobecně interpretovány jako podmínky.

**Generátor je referenční pro přesné rozmístění prvků:** běžné vykreslení `.puml` v PlantUML může mít jiné rozmístění. `.puml` obsahuje sémantiku, Python skript výslednou geometrii.
