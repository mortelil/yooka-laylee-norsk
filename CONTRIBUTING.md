# Bidra

## Bygg v0.2.0 med språkvalg

Bruk Python 3.10+, requirements.txt, Mono 6 med mcs og Mono.Cecil 0.11.1. Hold en ren spillkopi utenfor repoet. Kjør fra reporoten.

```sh
python sprakvalg.py "/sti/til/YookaLaylee" "/sti/til/Mono.Cecil.dll"
```

Pakk ut ZIP fra dist i en egen mappe. Følg README, kjør `python check.py "/sti/til/YookaLaylee"` der etter installasjon og prøv norsk, omstart, engelsk og fransk. Avinstaller mens norsk er valgt og kontroller originalfilene. Begge bygg bruker nb/. Frontend 10 beholdes fra originalen i v0.2.0. Bygg med bygg.py gjelder bare v0.1.0.


Meld feil under [Issues](https://github.com/mortelil/yooka-laylee-norsk/issues/new/choose). Oppgi spillsted, norsk tekst, forslag og versjon. Du trenger ingen Git-kunnskaper. Unngå private filstier, spillfiler og originaldialog.

Søk etter den norske teksten i `nb/`. Filnavnet viser tekstgruppe og nøkkelen er tekstens ID. Åpne fila på GitHub, velg blyanten, endre bare verdien og foreslå endringen i en egen gren eller fork. Velg «Compare & pull request» og beskriv sammenhengen. Les [språkguiden](TRANSLATION_GUIDE.md). Send bare bidrag du kan dele. Nye bidrag følger [samme lisensvilkår](LICENSE), MIT for kode og CC0 for egne rettigheter i oversettelse og dokumentasjon.

## Bygg fra en ren kopi

Pakk ut kildearkivet og åpne terminalen i rotmappa. Følg de to første kommandoene for din plattform i [README](README.md). Bruk en uendret fil fra eget spill utenfor repoet. På Linux kjører du

```bash
.venv/bin/python bygg.py "/sti/til/text.en_gb"
cd dist
sha256sum -c SHA256SUMS.txt
```

På Windows bruker du samme Python-sti som i README med `bygg.py` og full filsti. Sammenlign `Get-FileHash` for arkivet med SHA256SUMS.txt.

Bygget leser originalen, validerer UTF-8, grupper, ID-er, unntakslista i uendret.tsv, knapper, linjeskift og variabler. Det varsler om stor tekstvekst. Deretter pakkes zip-fila ut og installeres på en midlertidig kopi. Alle felt leses tilbake før avinstallasjon og bytekontroll. Resultatet ligger i dist/. Test også endringer i spillet. Hold originaler, byggefiler, logger og sikkerhetskopier utenfor Git.
