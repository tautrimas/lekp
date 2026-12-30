---
title: "Windows"
modified: "2023-07-12 14:57"
---

## Tvarkyklės

[LEKP.zip](FileLekp.md) (16 KB, „Windows“ 95/98/Me/2000/XP/2003)\
[LEKP\_vista.zip](FileLekpVista.md) (255 KB, „Windows Vista“ - „Windows“ 11)

[LEKPa\_1.1.zip](FileLekpa.md) (16 KB, „Windows“ 95/98/Me/2000/XP/2003)\
[LEKPa\_vista\_1.1.zip](FileLekpaVista.md) (256 KB, „Windows Vista“ - „Windows“ 11)

[Baltic+.zip](FileBaltic.md) (16 KB, „Windows“ 95/98/Me/2000/XP/2003)\
[Baltic+\_vista.zip](FileBalticVista.md) (256 KB, „Windows Vista“ - „Windows“ 11)

LEKP, LEKPa, Baltic+ išdėstymų instaliaciniai failai skirti **„Windows“ 98 – 11** operacinėms sistemoms.

Įdiegimas **iki „Windows XP“**:

1.  Išpakuojame archyvą (Išskleisti į...)
1.  Paleidžiame .msi bylą išpakuotame kataloge.
1.  Toliau \> Toliau \> Toliau...
1.  Instaliacija baigta.
1.  Atidarome Valdymo skydas \> Regiono ir kalbos pasirinktys \> Kalbos \> Duomenys.. \> Pridėti.. \> Antrame laukelyje susirandame Lietuvių (Baltic+, LEKP arba LEKPa) \> Gerai \> Gerai \> Gerai. Jei reikia, perkraukite kompiuterį, nors ne visada būtina.

Įdiegimas **„Windows 7 - 11“**:

1.  Išpakuojame archyvą.
1.  Paleidžiame setup.exe bylą.
1.  Atidarome archyvo katalogą *Caps* ir paleidžiame *Caps Lock į Backspace.reg*.
    1.  Alternatyva: <https://github.com/randyrants/sharpkeys> arba <https://learn.microsoft.com/en-us/windows/powertoys/>, bet čios programos daro tą patį - modifikuoja registro įrašą.
1.  Spaudžiame Yes.
1.  Sign out / Sign in dėl Caps Lock.
1.  Diegimas baigtas.

Išdiegimas vykdomas per *Valdymo skydas\>Pridėti arba šalinti programas* arba paleidžiant įdiegimo programą. Jei tai buvo Vista, reikia papildomai paleisti bylą *atstatyti.reg* iš atsisiųsto archyvo. Išdiegiant galima pasirinkti ir instaliacijos pataisymo (repair) funkciją, jei galvojate, kad sugadinote LEKP savo kompiuteryje.

## Microsoft Word

[Normal.dot](uploads/Main/Normal.dot) (31KB)\
[Normal.dotm](uploads/Main/Normal.dotm) (25KB)

Jei norite naudotis LEKP bei LEKPa išdėstymų trečiuoju lygmeniu **MS Word 2003/2007** teksto redaktoriuose, reikia pakeisti vieną failą. Jis panaikins visas su LEKP susikertančias Alt + Ctrl (trečiojo [lygmens](Lygmenys.md)) nuorodas programoje.

Parsisiųskite *Normal.dotm* arba *Normal.dot* ir užrašykite jį ant failo esančio čia: *C:\\Documents and Settings\\\[jūsų vartotojo vardas\]\\Application Data\\Microsoft\\Templates\\*. Jei norite, galite prieš tai padaryti originalaus failo kopiją, jei sugalvotumėte vėliau grįžti prie senųjų nustatymų.

Windows Vista/Windows 7/Windows 8 MS Office šablonų failo vieta kompiuterio diske:

„C:\\Users\\\[vartotojo vardas\]\\AppData\\Roaming\\Microsoft\\Addins“

arba

„C:\\Users\\\[vartotojo vardas\]\\AppData\\Roaming\\Microsoft\\Templates“

## AutoHotKey

[LEKPa\_scenarijus\_1.0\_BETA.zip](uploads/Main/LEKPa_scenarijus_1.0_BETA.zip)

Tai „AutoHotKey“ programa sukompiliuotas scenarijus, kuris leis Jums naudotis LEKP ir LEKPa išdėstymais be jokio įdiegimo proceso tais atvejais, kai vartotojas (Jūs) neturi administratoriaus teisių kompiuteryje. Tiesiog paleiskite programą.

**DĖMESIO**: Trečiasis [lygmuo](Lygmenys.md) (Alt Gr) veiks tik tuomet, kai bus pasirinktas trečiąjį lygmenį turintis išdėstymas (kad ir tas pats Lithuanian (Baltic)). Šiame lygmenyje gerai veikia tik [skaitmenys](SkaičiaiŽenklai.md) ir dar kai kurie ženklai. Pirmi du lygmenys turėtų veikti nepriekaištingai.
