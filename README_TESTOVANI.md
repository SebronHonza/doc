# StudentFlow – opravený UC diagram pro GitHub

Toto je nová pracovní verze vytvořená **mimo GitHub**. Žádné změny nebyly odeslány do repozitáře.

## Proč minulé SVG na GitHubu nevypadalo dobře

- Karta **Preview** samostatného SVG souboru zobrazovala průhledné okolí šachovnicí.
- Velké původní SVG se ve vyhrazeném prostoru zmenšilo, takže názvy UC a aktérů byly drobné.
- Světlé spojnice a text na tmavém náhledu měly malý kontrast.

Opravená verze má samostatná **neprůhledná** pozadí (`#FFFFFF` / `#0D1117`), kompaktnější šířku, větší písmo, silnější čáry, klasické vektorové postavičky aktérů a přesné vedení spojnic okolo UC. Barevné výplně a obrysy všech 14 elips i odstíny 20 vazeb vycházejí z původního schváleného návrhu.

## Nejjednodušší test v soukromém/testovacím repozitáři

1. Rozbal ZIP do kořenové složky testovacího repozitáře, aby zůstaly cesty `documents/INCEPTION/...`.
2. Nahraj soubory do svého **testovacího** repozitáře.
3. Na GitHubu otevři **`documents/INCEPTION/UC_NAHLED_TEST.md`**, nikoli `StudentFlow_UC_dark.svg`.
4. Zkus v nastavení GitHubu přepnout Light / Dark. Soubor Markdown automaticky použije správnou SVG variantu.

### Pozdější integrace do StudentFlow

V `documents/INCEPTION/USE_CASE.md` nahraď **pouze původní Mermaid blok diagramu** následujícím zápisem. Všechny ostatní popisy UC, tabulky a User Stories zůstávají beze změny.

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="StudentFlow_UC_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="StudentFlow_UC_light.svg">
  <img src="StudentFlow_UC_light.svg" alt="Use Case diagram StudentFlow: 3 aktéři a 14 případů užití">
</picture>
```

Soubory určené pro případný PR: `StudentFlow_UC.puml`, `StudentFlow_UC_light.svg`, `StudentFlow_UC_dark.svg`, `scripts/generate_uc_svg.py` a malá změna `USE_CASE.md`. `UC_NAHLED_TEST.md` a README jsou **jen pro test**, nemusí být součástí PR.

## Regenerace (pokud později upravíš texty)

Požadavek: **Python 3**, nejsou nutné další knihovny ani Graphviz.

```powershell
python scripts/generate_uc_svg.py
```

Zdroj `.puml` je PlantUML `@startdot` (Graphviz DOT). Generátor z něj čte přesné názvy, výplně a všechny vazby; geometrii a rozmístění určuje `generate_uc_svg.py`. To umožňuje udržet spojnice kolem elips a stabilní zobrazení na GitHubu. Script pouze vytváří místní SVG soubory a nikdy nevolá GitHub API.

Validace generátoru: 14 UC, 3 aktéři, 20 aktér–UC vazeb, generalizace vedoucího z člena.
