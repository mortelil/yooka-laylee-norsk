# Bidra

## Bygg v0.2.0 med språkvalg

Bruk Python 3.10+, requirements.txt, Mono 6 med mcs og Mono.Cecil 0.11.1. Hold en ren spillkopi utenfor repoet. Kjør fra reporoten.

```sh
python sprakvalg.py "/sti/til/YookaLaylee" "/sti/til/Mono.Cecil.dll"
```

Pakk ut ZIP fra dist i en egen mappe. Følg README, kjør `python check.py "/sti/til/YookaLaylee"` der etter installasjon og prøv norsk, omstart, engelsk og fransk. Avinstaller mens norsk er valgt og kontroller originalfilene.

Meld feil under [Issues](https://github.com/mortelil/yooka-laylee-norsk/issues/new/choose). Oppgi spillsted, norsk tekst, forslag og versjon. Du trenger ingen Git-kunnskaper. Unngå private filstier, spillfiler og originaldialog.

Søk etter den norske teksten i `nb/`. Filnavnet viser tekstgruppe og nøkkelen er tekstens ID. Åpne fila på GitHub, velg blyanten, endre bare verdien og foreslå endringen i en egen gren eller fork. Velg «Compare & pull request» og beskriv sammenhengen. Les [språkguiden](TRANSLATION_GUIDE.md). Send bare bidrag du kan dele.
