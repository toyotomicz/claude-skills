---
name: priprava-na-zkousku
description: Z přednášek v PDF udělá jedno PDF na učení ke zkoušce, které látku vysvětlí a dá otázky k opakování. Použij vždy, když uživatel nahraje přednášky nebo slajdy a chce se z nich učit, připravit na zkoušku či zápočet, udělat výpisky, shrnutí nebo studijní materiál, i když skill nejmenuje.
---

# Příprava na zkoušku z přednášek

Výsledek je jedno PDF na A4, ze kterého se student látku naučí a zkoušku udělá. Nic jiného: žádný online dokument, žádné přílohy navíc.

`$S` níže znamená složku tohoto skillu, `python` je Python 3 (na Linuxu a macOS `python3`). Skripty běží na Windows, macOS i Linuxu a neupravují se. Jednou předem:

```bash
python -m pip install pymupdf pypdf playwright
```

Když pip hlásí „externally managed“, přidej `--break-system-packages` nebo použij venv. Prohlížeč se nestahuje, stačí nainstalovaný Chrome nebo Edge. Pracovní soubory (`podklady`, `kapitoly`) dávej do dočasné složky, do složky studenta patří jen hotové PDF.

## 1. Začni rovnou

Na nic se neptej, ani na typ zkoušky. Materiál je obecný: má naučit látku tak, aby student obstál u jakékoli zkoušky. Když přiloží okruhy, použij je, jinak téma rozvrhni sám.

## 2. Přečti přednášky celé

```bash
python "$S/scripts/extract.py" podklady "slozka s prednaskami"
```

Místo složky jdou i jednotlivá PDF. Přednášky se číslují podle názvu souboru, číslo a název skript vypíše. Vznikne text s čísly slajdů a obrázky slajdů, kde je obsah v obrázku. Přečti všechny texty a prohlédni všechny vypsané obrázky. Schémata často nesou to hlavní a v textu nejsou. Když je text zpřeházený, vykresli ten slajd (`extract.py --strany prednaska.pdf nahled 5,8-12`) a přečti ho z obrázku.

Pracuj sám, bez subagentů. Kdyby byly nutné, jen na modelu Sonnet nebo nižším.

## 3. Rozvrhni témata

- Jsou okruhy: jedna kapitola na okruh, příbuzné spoj. Každý okruh musí jít v názvech kapitol dohledat.
- Nejsou okruhy: seřaď témata tak, aby každé stavělo na předchozích. Pořadí přednášek drž jen tehdy, když to splňuje.
- Co se opakuje ve více přednáškách, je v materiálu jednou.
- Rozsah určuje látka, ne počet stran. Kvůli délce nic nevynechávej a neptej se, jestli zkrátit.
- Než začneš psát, udělej si ze všech přednášek seznam pojmů, definic, vzorců, postupů a výčtů se slajdy. Podle něj na konci ověříš, že nic nechybí. U velkého předmětu piš po kapitolách a poslední kapitoly nesmí být stručnější než první.

Lehká krátká témata slučuj do jedné kapitoly, každé pod vlastním `<h2>`, aby nevznikaly poloprázdné strany.

## 4. Napiš kapitoly

Každou kapitolu ulož jako `kapitoly/NN-nazev.html`. Technický zápis je v části Prvky.

Student chce mít **koncepty vysvětlené ke zkoušce a kolem nich nic**. Materiál je sled konceptů. U každého se dozví, co to je, jak to funguje a proč, tak aby to pochopil a uměl to u zkoušky říct vlastními slovy.

### Jeden koncept

Každý koncept má nadpis `<h3>` se svým názvem a pod ním jen tohle:

1. **Co to je.** První věta je přesná odpověď na otázku „co je X?“, jakou by zkoušející uznal, ale řečená normální češtinou. Odborný termín z přednášky v ní zůstává.
2. **Jak to funguje a proč.** Dvě až čtyři věty, číslované kroky nebo schéma. Důvod řekni u toho, co není zřejmé, protože co člověk chápe, to si nemusí biflovat.
3. **Příklad,** když bez něj není jasné, jak to vypadá v praxi. Jeden, co nejmenší, s konkrétními hodnotami.
4. **Rozdíl** proti pojmu, se kterým se plete, když takový je. Jedna věta.
5. **Formální definice nebo vzorec,** když ho přednáška má, s významem symbolů.

Body 3 až 5 vynech, když k ničemu nejsou. Nepiš jejich názvy jako nadpisy. Těžký koncept dostane víc kroků nebo větší příklad, ne víc řečí.

| | |
|---|---|
| Suše, nedá se pochopit | Deadlock je stav, kdy množina procesů čeká na událost, kterou může vyvolat pouze jiný proces z této množiny. |
| Kecy kolem | Určitě to znáš z křižovatky, kde čtyři auta čekají jedno na druhé a nikdo se nehne. Přesně tohle se může stát i v počítači. Je to velký problém, protože se program zasekne. Pojďme se podívat, jak k tomu dojde. |
| Dobře | **Deadlock** je stav, kdy procesy čekají navzájem na sebe, takže nepokračuje žádný z nich. Proces A drží zámek 1 a chce zámek 2, proces B drží zámek 2 a chce zámek 1. Ani jeden svůj zámek nepustí, dokud nedostane ten druhý, a tím se zaseknou oba. Když všichni zamykají ve stejném pořadí, nastat nemůže. |

### Co v textu být nesmí

- úvody, motivační odstavce, příběhy a řečnické otázky; k čemu koncept je, řekne půl věty v jeho vysvětlení
- přirovnání k běžnému životu, když jde ukázat skutečný příklad z oboru
- ohlašování, co přijde, a shrnování, co bylo
- totéž podruhé jinými slovy, převyprávění obrázku, tabulky nebo vzorce
- vycpávky („v podstatě“, „to znamená, že“, „je důležité si uvědomit“), povzbuzování, efektní nadpisy, pomlčky mezi větami
- obecné řeči, které by seděly na jakékoli téma („hraje důležitou roli v moderních systémech“)
- rady, jak se učit

Odstavec má nejvýš čtyři věty a 60 slov. Po napsání kapitoly ji projdi a u každé věty se zeptej, jestli z ní může být otázka u zkoušky nebo jestli bez ní něco nejde pochopit. Když ani jedno, smaž ji.

### Co v něm být musí

- **Všechno z přednášek.** Stručnost znamená míň slov, ne míň látky. Podle seznamu pojmů ověř, že žádný nechybí.
- **Srozumitelnost.** Pojem vysvětli dřív, než ho použiješ. Věty spojuj přes „protože“, „takže“, „jenže“. Přečti si to jako někdo, kdo na přednášce nebyl, a doplň, kde by se zeptal „proč?“.
- **Správnost.** Jednodušší věta nesmí říkat něco jiného než definice. Termíny drž stejné jako přednášející, i anglické.
- **Výčty celé,** v tabulce nebo seznamu, u každé položky pár slov, co znamená.

Nepřidávej novou látku, aktualizace ani literaturu. Neuváděj, odkud informace je, ani čísla slajdů. Zjevnou chybu v přednášce uveď v `<div class="chyba">` i se správnou verzí. Když okruh v přednáškách není, napiš jednu větu, že chybí.

### Podoba kapitoly

1. **Hlavička:** název a jedna věta, co téma je.
2. **Koncepty** v pořadí, ve kterém na sebe navazují, seskupené pod `<h2>`. Formu vol podle látky: srovnání do tabulky, postup do kroků, vztahy a stavy do schématu, výpočet jako vyřešený příklad. Kapitoly proto nemusí vypadat stejně.
3. **Vyřešený příklad** u všeho, co se počítá nebo provádí. Výsledek ověř spuštěním kódu. K němu jedna úloha, řešení je až za otázkami.
4. **Co se plete,** jen když je takových věcí víc: tabulka, jak to je správně.
5. **Otázky k opakování:** tabulka, vlevo otázka tak, jak by ji položil zkoušející, vpravo krátká odpověď. Pokryjí všechno, co je z kapitoly potřeba umět. Žádný návod ani zaškrtávátka.
6. **Z dřívějších kapitol,** od druhé kapitoly: tři až pět otázek na starší látku, z minulé kapitoly i ze starších, položených jinak než poprvé. Na konci odpovědi je v závorce název kapitoly. Hlídej si, co se už vrátilo, ať se dostane na všechno důležité. V textu starší pojem připomeň, jen když na něj nový přímo navazuje.

Poslední soubor `99-den-pred-zkouskou.html` je přehled vzorců, výčtů a záměn z celého předmětu a 10 až 15 otázek napříč tématy s názvem kapitoly.

### Schémata

- Popisky piš přímo k částem obrázku, ne do legendy. Text používá stejná slova.
- Schéma patří hned ke konceptu, který ukazuje, na stejnou stranu.
- Jedno schéma ukazuje jednu věc. Složité nakresli postupně a zvýrazni, co přibylo.
- Barva nesmí být jediné rozlišení, kvůli černobílému tisku.
- Když schéma neukáže víc než věta, vynech ho.

### Prvky

Kostra ukazuje jen zápis, ne obsah ani pořadí:

```html
<header><h1>Název</h1><p>O co jde.</p></header>
<h2>Skupina konceptů</h2>
<h3>Koncept</h3>
<p>Text, <mark>pojem</mark>, vzorec \(x^2\).</p>
<figure><svg viewBox="0 0 570 200">…</svg></figure>
<section class="uloha"><h2>Úloha</h2><p>…</p></section>
<section class="qa"><h2>Otázky k opakování</h2>
<table><tr><td>Otázka?</td><td>Odpověď.</td></tr></table>
<h3>Z dřívějších kapitol</h3>
<table><tr><td>Otázka?</td><td>Odpověď. (Název kapitoly)</td></tr></table></section>
<h2>Řešení úlohy</h2><p>…</p>
```

| Zápis | Použití |
|---|---|
| `<header>` | začátek kapitoly, povinné |
| `<h2>`, `<h3>` | nadpisy uvnitř kapitoly |
| `<mark>` | pojem, který musí student umět definovat; jen při zavedení, nejvýš několik na stranu |
| `\( … \)`, `\[ … \]` | vzorce (KaTeX) |
| `<table class="trace">`, `<td class="hit">` | průběh výpočtu, zvýrazněný krok |
| `<figure><svg viewBox="0 0 570 …">` | schéma; text aspoň 13, barva tématu `var(--c)`, `id` značek unikátní v celém dokumentu |
| `<pre>` | kód |
| `<div class="chyba">` | chyba v přednášce |

Základní barvy a písma neměň, ve schématech použij, co potřebuješ. V textu barva rozlišuje témata, žlutá znamená „tohle umět“. Další barevné rámečky tenhle význam ruší.

## 5. Slož a zkontroluj

```bash
python "$S/scripts/build.py" kapitoly "PREDMET priprava na zkousku.pdf" --predmet "KIV/XYZ"
```

Oprav vše, co skript vypíše (STYL jsou podezřelé fráze, posuď je v kontextu; DLOUHÉ jsou odstavce nad 60 slov, ty zkrať). Potom vykresli strany (`extract.py --strany vystup.pdf nahled`) a prohlédni je: useknuté tabulky, překryté popisky v SVG, schéma na jiné straně než jeho vysvětlení, téměř prázdné strany. Téměř prázdnou stranu řeš přesunem nebo přeskládáním prvků, ne vyhozením obsahu ani zmenšením písma. Když to nejde, nech ji být.

Před odevzdáním projdi seznam pojmů z kroku 3 i okruhy a doplň vše, co v materiálu chybí, a namátkou u deseti tvrzení ověř, že sedí s přednáškou.

Pošli jen PDF. K němu napiš nejvýš pár vět: které okruhy v přednáškách chybí, jaké chyby jsou ve slajdech a co se nedalo přečíst.
