---
title: "Prisegimas"
modified: "2009-11-19 11:48"
---

Failai ir paveikslėliai laikomi GitHub, kartu su puslapių tekstu.

## Kaip įkelti failą

1.  Atidaryk [GitHub įkėlimo puslapį](https://github.com/tautrimas/lekp/upload/master/content/uploads/Main).
1.  Nutempk failą į langą arba išsirink jį iš kompiuterio.
1.  Trumpai aprašyk, ką įkeli, ir patvirtink.

Jei GitHub neleidžia kelti failų, vadinasi, neturi teisės keisti svetainės tiesiogiai. Tuomet yra du keliai:

-   Pasidaryk [savo kopiją](https://github.com/tautrimas/lekp/fork) (*Fork*). Joje atidaryk katalogą `content/uploads/Main`, spausk **Add file**, **Upload files**, o įkėlęs – **Contribute**, **Open pull request**.
-   Arba tiesiog prisek failą prie naujos žinutės [aptarimuose](https://github.com/tautrimas/lekp/issues) ir parašyk, kuriam puslapiui jis skirtas.

## Kaip įdėti failą į puslapį

Įkeltas failas pats puslapyje neatsiras. [Redaguok](Redagavimas.md) puslapį ir įrašyk nuorodą arba paveikslėlį:

```
[Mano failas](uploads/Main/failo_vardas.zip)

![Paveikslėlio aprašymas](uploads/Main/paveikslelis.png)
```

Tą patį failą galima naudoti bet kuriame puslapyje, bet kiek kartų.

## Verta žinoti

-   Per naršyklę galima įkelti iki **25 MB** dydžio failą.
-   Paveikslėlius galima dėti ir į [`content/images`](https://github.com/tautrimas/lekp/tree/master/content/images) katalogą. Tuomet kelias puslapyje yra `images/paveikslelis.png`.
-   Didžiosios ir mažosios raidės failo varde skiriasi. Tarpų verčiau nenaudok.
-   Jei failo nurodytu keliu nėra, vietoje nuorodos matysis pilkas tekstas.
-   Viskas, ką įkeli, matoma viešai ir lieka pakeitimų istorijoje.

**Įkėlei neteisingą failą?** Įkelk teisingą tuo pačiu vardu ir jis pakeis senąjį. Jei failą reikia ištrinti, parašyk [aptarimuose](https://github.com/tautrimas/lekp/issues), kurį ir kodėl.
