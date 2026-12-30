---
title: "Redagavimas"
modified: "2009-11-19 12:12"
---

Norėdamas pakeisti puslapį, spausk **Redaguoti** viršuje dešinėje. Slaptažodžio nebereikia, užtenka nemokamos [GitHub](https://github.com) paskyros.

## Kaip pakeisti puslapį

1.  Spausk **Redaguoti**. Atsidarys puslapio tekstas GitHub redaktoriuje. Jei GitHub pasiūlys pasidaryti savo kopiją (*Fork this repository*), sutik.
1.  Pakeisk tekstą. Kortelė **Preview** apytiksliai parodys, kaip jis atrodys.
1.  Spausk **Commit changes...**, trumpai aprašyk, ką pakeitei, ir patvirtink (**Propose changes**).
1.  Kitame lange spausk **Create pull request**. Taip tavo pasiūlymas pasieks svetainės prižiūrėtoją.

Kai pasiūlymas bus priimtas, svetainė netrukus atsinaujins pati. Tad būk drąsus: netyčia nieko nesugadinsi.

## Teksto formatavimas

Puslapiai rašomi *Markdown* kalba ([išsami dokumentacija anglų kalba](https://pandoc.org/MANUAL.html#pandocs-markdown)). Dažniausiai pakanka šių dalykų:

```
## Antraštė

**Paryškintas** ir *pasviręs* tekstas.

-   Sąrašo punktas
-   Kitas punktas

[Nuoroda į puslapį](DUK.md)

[Nuoroda į kitą svetainę](https://example.com)

![Klaviatūra, kurią padariau pats](images/mano_klaviatura.png)
```

-   **Paryškinimas** naudojamas tuomet, kai reikia atkreipti skaitytojo dėmesį, kai teksto daug.
-   **Antraštės** atskiria teksto fragmentus. Prieš antraštę ir prieš sąrašą palik tuščią eilutę.
-   **Nuorodos** yra patys svarbiausi elementai. Kuo daugiau saitų tarp puslapių, tuo smagiau. Vidiniams puslapiams rašyk failo vardą su `.md`, išoriniams – pilną adresą. Jei puslapio tokiu vardu nėra, patikrinimas GitHub svetainėje nepavyks ir pasiūlymo nebus galima priimti, kol nuorodos nepataisysi.
-   **Paveikslėlių** nedėk tiesiai iš kitų svetainių, nes taip vogiame srautą ir tampame priklausomi (o ką, jei šeimininikai ištrins paveiksliuką?). Geriau [prisek](Prisegimas.md) juos. Laužtiniuose skliaustuose trumpai aprašyk, kas pavaizduota.

Failo pradžioje tarp dviejų `---` eilučių yra puslapio pavadinimas ir kiti duomenys. Šių eilučių neištrink.

## Naujas puslapis

1.  Atidaryk [naujo failo formą](https://github.com/tautrimas/lekp/new/master/content).
1.  Įrašyk failo vardą be tarpų, su galūne `.md`. Pavyzdžiui, `ManoPuslapis.md` taps puslapiu *lekp.info/ManoPuslapis*.
1.  Failą pradėk pavadinimu, o po jo rašyk tekstą:

    ```
    ---
    title: "Mano puslapis"
    ---

    Čia rašyk tekstą.
    ```

1.  Išsaugok taip pat, kaip ir keisdamas seną puslapį.

Nepamiršk įdėti nuorodos į naująjį puslapį kituose puslapiuose, kad jį kas nors rastų. Gali [pasiūlyti ir meniu punktą](MeniuSiūlymai.md).
