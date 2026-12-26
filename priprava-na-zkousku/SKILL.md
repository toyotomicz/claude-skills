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
- Rozsah určuje látka, ne počet stran. Všechno z přednášek v materiálu musí být, kvůli délce nic nevynechávej a neptej se, jestli zkrátit. Zároveň ale piš co nejmíň slovy, viz Stručnost.
- Než začneš psát, udělej si ze všech přednášek seznam pojmů, definic, vzorců, postupů a výčtů se slajdy. Podle něj na konci ověříš, že nic nechybí. U velkého předmětu piš po kapitolách a poslední kapitoly nesmí být stručnější než první.

Lehká krátká témata slučuj do jedné kapitoly, každé pod vlastním `<h2>`, aby nevznikaly poloprázdné strany.

## 4. Napiš kapitoly

Každou kapitolu ulož jako `kapitoly/NN-nazev.html`. Technický zápis je v části Prvky.

U každého tématu se nejdřív rozhodni, **čím se dá nejlíp pochopit**, a podle toho kapitolu postav. Kapitoly nemají vypadat všechny stejně. Možnosti, ze kterých vybírat, kombinovat je a vymýšlet další:

- jeden příklad, který se celou kapitolou postupně rozvíjí
- něco, co nefunguje, a postupná oprava, až z ní vyjde probíraná metoda
- srovnání dvou podobných věcí na stejném zadání
- průchod algoritmem nebo protokolem krok po kroku
- velké schéma, které se po částech vysvětlí
- skutečná situace nebo chyba z praxe, popsaná krátce
- odvození vzorce z toho, co má měřit
- časová osa, rozhodovací strom, mapa vztahů, tabulka

Příklady ber z oboru a z běžného života a střídej je. Stejně tak kresli různá schémata podle toho, co má být vidět, ne pořád krabičky se šipkami.

Pevné je jen tohle:

1. **Hlavička** s jednou až třemi větami, co to je.
2. **Čtenář se dozví, k čemu to je**, dřív než přijde formální definice. Každý pojem je vysvětlený dřív, než se použije.
3. **Co se počítá nebo provádí, má vyřešený příklad** s konkrétními čísly. Výpočet ověř spuštěním kódu. K počítání a postupům přidej i úlohu, řešení dej až za otázky k opakování.
4. **Co se plete**, jen kde to u tématu opravdu hrozí: podobné pojmy a časté omyly, u každého jak je to správně a proč. Nadpis i text jsou obecné, bez zmínky o testu nebo typu zkoušky.
5. **Otázky k opakování** na konci: vlevo otázka, vpravo krátká odpověď. Musí pokrýt všechno, co je z kapitoly potřeba umět, protože vybavování z paměti učí víc než další čtení. Žádné samostatné shrnutí se stejným obsahem. Jen nadpis a tabulka: žádný návod, jak se učit, žádná zaškrtávátka ani plán opakování.
6. **Návrat ke starší látce** od druhé kapitoly dál, viz níže.

Poslední soubor `99-den-pred-zkouskou.html` je stručný přehled navíc, nic nenahrazuje: vzorce, výčty a záměny z celého předmětu a 10 až 15 otázek napříč tématy, u každé číslo nebo název kapitoly.

Výčty bez hloubky (druhy, výhody, nástroje) patří do krátké tabulky nebo rovnou do otázek. Nerozepisuj je do odstavců, ale uveď je celé.

### Obsah drž podle přednášek

Přednášky určují, co se probírá. Nepřidávej novou látku, aktualizace ani literaturu. Přidej k ní jen takové vysvětlení, příklad nebo schéma, bez kterého by se nedala pochopit.

V materiálu nikde neuváděj, odkud informace je: žádná čísla slajdů a přednášek, žádné „podle slajdu“ ani „mimo slajdy“. Čísla slajdů si drž jen v pracovním seznamu pojmů kvůli kontrole.

Zjevnou chybu v přednášce uveď v `<div class="chyba">` i se správnou verzí, ať student ví, proč se to liší. Když okruh v přednáškách není, napiš jednu větu, že chybí, a nedomýšlej ho.

### Jak vysvětlit koncept

Tohle je hlavní účel materiálu. Student má koncept po přečtení umět vlastními slovy vysvětlit někomu jinému. Těžký koncept proto odpoví na otázky níže, na většinu z nich jednou větou. Lehkému stačí myšlenka, krátký příklad a přesná definice:

1. **Jaký problém řeší?** Co by bylo špatně nebo by nešlo bez něj.
2. **Jaká je hlavní myšlenka?** Jednou nebo dvěma větami, bez termínů, které ještě nezazněly.
3. **Jak to funguje na konkrétním případu?** Jeden malý příklad s opravdovými hodnotami, dotažený do konce. Druhý jen tehdy, když ukáže něco jiného.
4. **Proč to funguje a proč je to udělané takhle?** Důvod u podmínek a kroků, které nejsou zřejmé.
5. **Jak zní přesně?** Definice nebo vzorec, a každá jeho část propojená s příkladem.
6. **Od čeho to odlišit a kdy to neplatí?** Nejbližší podobný pojem vedle sebe na stejném příkladu.

Nejsou to nadpisy ani šablona, text má plynout. Na jeden koncept se soustřeď, dokud není hotový, teprve pak přejdi na další.

**Aby si to zapamatoval:**

- Navazuj nový pojem na to, co už v materiálu bylo, a řekni jak.
- Dej konceptu něco, čeho se paměť chytí: jeden výrazný příklad, obrázek, kontrast dvou věcí nebo důvod názvu („živost, protože systém pořád něco dělá“). Mnemotechniku jen u výčtů, které nejde odvodit.
- U výčtů ukaž logiku, podle které jdou poskládat, místo holého seznamu.
- Vrať se ke stejnému příkladu, když přijde navazující koncept.

### Návrat ke starší látce

Co se jednou naučí a už se neobjeví, to se do zkoušky zapomene. Starší látka se proto v dalších kapitolách vrací dvěma způsoby:

- **V textu**, kde na ni nová věc navazuje nebo se s ní plete. Připomeň ji jednou větou a hned ji použij. Když souvislost není, nevymýšlej ji.
- **V otázkách.** Pod otázky k opakování dej `<h3>Z dřívějších kapitol</h3>` a druhou tabulku se třemi až pěti otázkami. Míchej minulou kapitolu s těmi, které jsou několik kapitol zpátky, a přednost dej těžkým věcem a záměnám. Otázku polož jinak než poprvé, nejlíp na novém případu nebo ve srovnání s dnešním tématem, aby nešlo jen poznat zapamatovanou větu. Na konec odpovědi dej do závorky název kapitoly.

Veď si seznam, co se už vrátilo, ať se během materiálu dostane na všechny důležité koncepty a neopakují se pořád tytéž.

### Otázka na začátku tématu

Kdo si nejdřív tipne, čte pak pozorněji, protože čeká na odpověď. Téma proto může začít konkrétní situací, která přirozeně končí otázkou, a výklad na ni odpoví.

- Je to obyčejný odstavec a první věta výkladu. Bez rámečku, bez nadpisu, bez „zkus si tipnout“ a „než budeš číst dál“.
- Jde odpovědět selským rozumem nebo z předchozích kapitol, bez znalosti nového pojmu. Nejlepší je taková, kde první tip bývá vedle.
- Další odstavec na ni opravdu odpoví a řekne proč. Hlavička kapitoly odpověď neprozradí.
- Použij ji jen tam, kde se sama nabízí, zhruba u každého druhého až třetího tématu. Kde by byla nucená, začni rovnou výkladem.

Dobře: „Dvě vlákna najednou zvýší stejnou proměnnou o jedničku. Na začátku je v ní nula. Co v ní bude na konci?“ Výklad pak ukáže, že to může být 2, ale i 1, a proč.
Špatně: „Víš, co je to souběh?“ (bez znalosti pojmu nejde odpovědět) nebo „Proč je to tak důležité?“ (otázka pro efekt).

### Schémata

Text a obrázek mají fungovat jako jedna věc, ať čtenář nemusí přeskakovat očima a párovat si je.

- Popisky piš přímo k částem obrázku, ne do legendy pod ním ani jako čísla vysvětlená jinde.
- Obrázek patří hned k odstavci, který ho vysvětluje, na stejnou stranu. Text používá stejná slova jako popisky.
- Jedno schéma ukazuje jednu myšlenku. Složité nakresli postupně ve dvou až třech krocích a v každém zvýrazni, co přibylo.
- Zvýrazni barvou to, o čem je právě řeč, zbytek nech neutrální. Barva nesmí být jediné rozlišení, kvůli černobílému tisku.
- Žádné ozdobné obrázky. Když schéma neukáže víc než věta, vynech ho.

### Stručnost

Student výslovně řekl, že materiál byl hrozně ukecaný. Chce to pochopit napoprvé, ale z co nejmenšího počtu slov. Látka se nevynechává, škrtají se slova kolem ní.

- **Odstavec má dvě až čtyři krátké věty** a jednu myšlenku. Nad 60 slov ho zkrať nebo rozděl.
- **Každou věc řekni jednou.** Neopakuj ji jinými slovy, neoznamuj, co přijde, a neshrnuj, co bylo.
- **Rovnou k jádru.** Úvodní situace jsou jedna až dvě věty, ne příběh.
- **Co jde ukázat, nepopisuj.** Postup patří do číslovaných kroků, srovnání do tabulky, vztahy do schématu. Text k nim řekne jen to, co z nich není vidět.
- **Co je na obrázku nebo ve vzorci, znovu nepřevyprávěj.** U vzorce vysvětli symboly a smysl, ne každý znak větou.
- **Žádné vycpávky:** „v podstatě“, „jak už bylo řečeno“, „jinak řečeno“, „je dobré vědět, že“, „to znamená, že“.

| Ukecaně | Stručně |
|---|---|
| Když máš zásobník, tak si ho můžeš představit jako hromádku talířů, kde vždycky přidáváš nahoru a taky vždycky bereš shora. To znamená, že ten talíř, který jsi tam dal jako poslední, půjde pryč jako první. Tomuhle principu se říká LIFO. | Ze zásobníku vždy odebíráš to, co jsi vložil naposled (LIFO). Proto se hodí na volání funkcí: skončit musí nejdřív ta, která se zavolala poslední. |

Po napsání každé kapitoly ji projdi znovu a škrtej. U každé věty se zeptej, co by čtenáři chybělo bez ní. Když nic, smaž ji. Obvykle jde pryč třetina slov. Pak ověř podle seznamu pojmů, že nezmizela žádná látka.

### Jak psát

Piš tak, jak by to spolužák, který tomu rozumí, vysvětloval druhému u stolu: krátkými větami, v souvislostech a normální češtinou. Cílem je, aby to čtenář pochopil napoprvé. Suchý sled definic je stejná chyba jako AI omáčka.

**Aby se to dalo pochopit:**

- Začni situací nebo problémem, který čtenář zná nebo si ho umí hned představit. Pojem přijde jako odpověď na něj.
- Říkej proč, stačí půl věty. Důvod patří k tomu, co není zřejmé: co by se stalo, kdyby to tam nebylo. „Z každého stavu musí vést přechod“ se zapomene, „protože cesta má být nekonečná a jinak by se někde zasekla“ ne.
- Věty na sebe navazují přes „takže“, „protože“, „jenže“, „kdyby“. Když jde pořadí vět prohodit a nic se nestane, je to výčet, ne vysvětlení.
- Nepřeskakuj kroky, na kterých výklad stojí. Co student magisterského studia zná, nevysvětluj.
- Kde se lidi obvykle zamotají, řekni to rovnou a ukaž, jak si to srovnat.
- Oslov čtenáře („máš“, „dostaneš“, „všimni si“), když to větu zjednoduší. Činný rod místo trpného: „automat přečte stav“, ne „stav je načten“.
- Přirovnání použij, když opravdu sedí a pomůže. Řekni, kde přestává platit.
- Vzorec přelož do věty a řekni, co se stane, když se některá část zvětší nebo změní.

**Aby to bylo správně:** lidské vysvětlení nesmí být nepřesné. Po vysvětlení vždy uveď přesnou definici nebo zápis tak, jak ho má přednášející, protože ten chce slyšet u zkoušky. Zjednodušení, které neplatí vždy, označ. Po dopsání si u každého odstavce ověř, že neříká něco jiného než definice.

**Aby to neznělo jako AI:** žádné uvítání a povzbuzování, žádné „klíčové je“, „je důležité si uvědomit“, „není to jen X, ale i Y“, žádné efektní nadpisy („Kouzlo cyklu“), otázky pro efekt (otázka na začátku tématu podle pravidel výše je v pořádku), trojice pro rytmus, shrnující tečka na konci odstavce ani pomlčky mezi větami.

Odborné termíny drž stejné jako přednášející, i anglické.

| | Ukázka |
|---|---|
| Roboticky | Normalizace je proces dekompozice relací za účelem eliminace redundance. |
| AI omáčka | Představ si databázi jako knihovnu! Normalizace je klíčem k pořádku. |
| Dobře | Když máš u každé objednávky opsanou i adresu zákazníka, musíš ji při stěhování změnit na všech místech. Jedno přehlédneš a v databázi jsou dvě různé adresy. Normalizace proto tabulku rozdělí: adresa je jednou u zákazníka a objednávka na něj jen odkazuje. |

Hutně piš jen v tabulkách, v otázkách k opakování a v přehledu na den před zkouškou. Tam už čtenář látku chápe a potřebuje ji rychle projít.

Test před odevzdáním: přečti si vysvětlení jako někdo, kdo na přednášce nebyl. Kde by se zeptal „a proč?“ nebo „co to znamená?“, tam doplň odpověď.

### Prvky

Kostra ukazuje jen zápis, ne obsah ani pořadí:

```html
<header><h1>Název</h1><p>O co jde.</p></header>
<h2>Nadpis</h2>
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
