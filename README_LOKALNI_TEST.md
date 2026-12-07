# StudentFlow – UC diagram, finální návrh č. 5

Zdroj: repozitář `KulisciOsu/StudentFlow`, `documents/INCEPTION/USE_CASE.md`.
Tento balíček je **pouze pro lokální ověření**. ChatGPT v repozitáři nic nevytvářel, neupravoval ani neposílal.

## Co balíček obsahuje

| Soubor | Účel |
| --- | --- |
| `documents/INCEPTION/StudentFlow_UC.puml` | Upravitelný zdroj ve formátu PlantUML `@startdot` / Graphviz DOT |
| `documents/INCEPTION/StudentFlow_UC_light.svg` | Finální SVG pro světlé téma GitHubu |
| `documents/INCEPTION/StudentFlow_UC_dark.svg` | Finální SVG pro tmavé téma GitHubu |
| `scripts/generate_uc_svg.py` | Reprodukovatelná regenerace obou SVG z `.puml` |
| `USE_CASE_NAHRADNI_BLOK.md` | HTML blok `<picture>` pro vložení do původního Markdownu (pomůcka, ne soubor do PR) |

## Jak vyzkoušet ve VS Code

1. Rozbal ZIP **do kořenové složky lokálního klonu StudentFlow**. Souborům z balíčku zůstane jejich adresářová struktura. Ostatní projektové soubory tím není třeba přepisovat.
2. Otevři `documents/INCEPTION/USE_CASE.md`.
3. Pod nadpisem `## Diagram případů užití` najdi původní blok ` ```mermaid` až po jeho ukončovací ` ``` `.
4. **Nahraď pouze tento Mermaid blok** HTML značkou `<picture>` z `USE_CASE_NAHRADNI_BLOK.md` (bez úvodního HTML komentáře). Ostatní části souboru včetně textu `UC04 spouští člen týmu ...`, tabulky a User Stories ponech přesně beze změny.
5. Lokálně soubory prohlédni ve VS Code (SVG preview) nebo v prohlížeči. Pro test přepínání podle GitHub tématu doporučuji zobrazit Markdown v **tvém vlastním testovacím repozitáři** a přepínat GitHub Appearance mezi Light a Dark. Pouhý Markdown preview ve VS Code nemusí přepínání `<picture>` simulovat stejně jako GitHub.
6. Až budeš chtít PR v StudentFlow, sám vytvoř větev a přidej nové soubory a minimální změnu v `USE_CASE.md`. ChatGPT do GitHubu nic nezapisuje.

## Regenerace po změně `.puml`

K přesnému vykreslení schváleného vzhledu (včetně vedení spojnic okolo UC) nestačí samotné vykreslení v PlantUML. Použij přiložený skript:

**Požadavky:** Python 3 a Graphviz (`neato` dostupné přes PATH).

V kořeni projektu spusť v terminálu VS Code:

```powershell
python scripts/generate_uc_svg.py
```

Skript přepíše **pouze lokální** soubory `StudentFlow_UC_light.svg` a `StudentFlow_UC_dark.svg`. Při každém běhu kontroluje 14 UC, 20 vazeb a dědičnost rolí. Generátor nemá žádný přístup k GitHubu a neprovádí commit ani push.

**Pozor:** Jednotlivé pozice/elipsy jsou kvůli přesnému trasování nastavené ručně. Změny rozložení nebo nových UC mohou vyžadovat úpravu pozic v `.puml` a trasovacích souřadnic ve skriptu.

## Zachované údaje

- 14 případů užití UC01–UC14 a jejich původní názvy;
- aktéři `Člen týmu`, `Vedoucí týmu`, `Vyučující`;
- 20 asociací aktér → UC (10 člen, 6 vyučující, 4 vedoucí);
- dědičnost `Vedoucí týmu` → `Člen týmu`;
- rozdělení barev všech elips a jejich spojnic z návrhu č. 5;
- transparentní okolí a jemně šedomodré pozadí systému `#E6ECF3`.

## Doporučený budoucí obsah PR

- `documents/INCEPTION/USE_CASE.md` – změnit pouze jeden diagramový blok;
- `documents/INCEPTION/StudentFlow_UC.puml` – přidat;
- `documents/INCEPTION/StudentFlow_UC_light.svg` – přidat;
- `documents/INCEPTION/StudentFlow_UC_dark.svg` – přidat;
- `scripts/generate_uc_svg.py` – přidat, aby grafiku šlo kdykoli obnovit.

Markdown lze na GitHubu zapsat takto:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="StudentFlow_UC_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="StudentFlow_UC_light.svg">
  <img src="StudentFlow_UC_light.svg" alt="Use Case diagram systému StudentFlow – 3 aktéři, UC01 až UC14, oprávnění a dědičnost rolí">
</picture>
```
