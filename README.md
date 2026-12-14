###Frankly, a Really Elaborate and Accurate Kinematical Schematics
---
##Spuštění programu:

Pro spuštění stačí pull tohoto repozitáře a spuštění main.py. Program používá následující knihovny:

-Numpy

-Scipy
-Copy

-Matplotlib

-CustomTKinter

---
##Obsluha programu:

**DŮLEŽITÉ:** Každý pojmenovaný objekt musí mít unikátní jméno 

**Přidávání těles:** Po kliknutí na *Přidej těleso* stačí zadat jeho polohu a rozměry. Pro tyč je zadána délka, pro objímku délka a šířka a pro válec vzdálenost dna válce, hloubka válce a šířka, vždy v tomto pořadí. Pole pro rozměry, která jsou pro daný typ tělesa nepotřebná jsou ignorována (např. rozměr 2 u tyče)

**Přidávání rámů:** Pro přidání rámu stačí kliknout na *Přidej rám*, zadat jeho polohu a jméno. V případě posuvného rámu je nutné zadat ještě délku. 

*Pozn.: Rámem je myšleno zobrazení rámu u daného typu vazby, ne rám ve standartním pojetí mechaniky*

**Přidávání vazeb:** Vazby jsou definovány jménem a polohou v lokálním souřadnicovém systému (LSS) vazbených těles. V případě rotační vazby jsou zadávány lokální vektory polohy kloubu. Pro posuvnou vazbu je zadán vektor kolmý na osu posuvu, jehož konec na ní právě leží. V rámci relativní polohy těles je možné zvolit polohu osy posuvu. Je nutné ji zvolit tak, aby neprocházela ani jedním ze dvou počátků LSS. Vetknutí funguje analogicky k rotační vazbě, ale úhel mezi tělesy zůstává konstantní a je třeba jej zadat. Pokud není zadán, je vypočítán z aktuální polohy těles.

Jelikož vazby fungují principem master-slave (hlouběji zakomentováno v kódu), je nutné správně volit pořadí vazbení těles (Při tvorbě nové vazby je těleso 1 master a těleso 2 slave). Pro vazby fungují následující pravidla:
1. V každé vazbě k rámu je rám master
2. Z každého tělesa musí být možné se dostat do rámu směrem slave ->master

*Pozn.: Tato pravidla by měla být schopna obsáhnout jakoukoli mechanickou strukturu, ale důkaz v rámci teorie grafů na to nemám*

**Přidávání požadavků:** Požadavky mohou být absolutní, nebo relativní. Absolutní požadavek je kladen na těleso, tedy do pole *Jméno* je zadáno jméno daného tělesa. Pak je požadována jeho poloha v globálním souřadnicovém systému odpovídající hodnotě zapsané do pole *Hodnota*. Do pole *Souřadnice* je nutno napsat "x", "y", nebo "fi", dle čehož je nastavený "směr" požadavku. Relativní požadavek je kladen na vazbu, tedy do pole *Jméno* je zapsáno jméno vazby. Zadán je pak požadavek na relativní souřadnici. V případě rotační vazby je to úhel v radiánech (=úhel tělesa 2 - úhel tělesa 1) a v případě posuvné vazby vzdálenost průmětů počátků LSS na osu posuvu. Na vetknutí může být kladen požadavek, ale nebude zohledněn, jelikož mu nelze přiřadit relativní souřadnici.

**Kreslení:** Pro vykreslení stačí stisknout tlačítko *Kresli*. Program najde polohu, která splňuje vazebné podmínky a požadavky a vykreslí ji.

**Mazání:** Pro odstranění prvku z mechanismu stačí napsat jeho jméno. Odstraněn je pak samotný prvek i prvky, které se na něj odkazují. Pro smazání požadavku je nutné zadat "#<index požadavku>", přičemž jsou indexovány od nuly.
