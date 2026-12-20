# Felles installatør – Yooka-Laylee

Samme PySide6-grensesnitt og installasjonsmotor som Lil Gator Game og Untitled Goose Game. Denne adapteren støtter Windows x64 / Proton og native Linux x64. Spillfiler, Steam-ID, kontrollsummer, oppstartsveiledning og payload per plattform ligger i bundle/game.json.

## Bygg

Bruk Python 3.12 og .NET SDK 8. Installer Python-avhengigheter fra installer/requirements.txt. Kjør:

```
python -m unittest discover -s installer/tests -v
python installer/package.py --build
```

GitHub Actions bygger på Windows og Ubuntu 22.04 og starter den ferdige appen. Build_mod.py bruker offentlige .NET 3.5-referansebiblioteker og BepInEx/Mono.Cecil fra hash-låste byggeinnganger. Ingen spillfiler er nødvendige for bygging eller inkludert i utgivelsen.

- app.py: felles vindu, bakgrunnsarbeid og variantavhengig Steam-veiledning.
- core.py: Steam-søk, variantvalg, kontroll av originalfiler, transaksjon, kvittering og fjerning. Skriptrettigheter bevares også ved tilbakeføring. Eksisterende BepInEx-innstillinger overskrives ikke.
- package.py/build_mod.py: Yooka-Laylee-adapter, deterministisk C#-bygg og pakking.
- mod/NorskPatcher.cs: BepInEx-preloader som legger til et virtuelt språkvalg og kaller tekstoverlegget etter lasting av engelske tekster. Original Assembly-CSharp.dll skrives aldri.
- mod/YookaNorsk.cs: egne oversatte tekster i minnet, med originaltekst for uendrede felt. Norsk.valg lagres separat.
- mod/prepare_mono.sh: native Linux får et lokalt alias til spillets egen libmono.so, som MonoMod ellers leter etter som libmonosgen-2.0.so. Det endrer ikke eller distribuerer spillbiblioteket. Eksisterende fremmede alias/filer avvises.

Det offisielle run_bepinex.sh har to tillegg før native oppstart: kjøring av prepare_mono.sh og BepInEx/native i LD_LIBRARY_PATH. Dette skjer etter Steam-bootstrapperens omstart. BepInEx 5.4.23.6 og den offisielle Doorstop-kildekoden distribueres med egne lisenser.

En separat ZIP inneholder bare modfilene og native oppstartstilpasning, med manuell veiledning. gui-kilder.zip inneholder installatør-/modkilder og tilsvarende Qt/PySide6-kilder.

## Grenser

Eksisterende lasterfiler må matche det testede oppsettet. Egne konfigurasjonsvalg bevares hvis nødvendige oppstartsvalg allerede stemmer. Fremmede filer og eldre direkte patcher avvises. Avinstallasjon fjerner registrerte, uendrede modfiler; BepInEx og lagrede spill beholdes. Etter strømbrudd beholdes lås og recovery-mappe for manuell avklaring. Lokale spillfiler forutsettes ikke endret samtidig av andre prosesser.

Native Linux-testene bruker egen innstillingsmappe og testplugin. Testene deaktiverer Steam-integrasjon i minnet og prøver språkvalg og tekster, ikke full spilling. Testkode og spillfiler følger ikke med programpakkene. Se TESTRESULTATER.md.

## Felles repo

Installatøren er foreløpig kopiert fra de andre spillrepoene og utvidet med varianter. Et eget repo for UI, motor, tester og byggelogikk anbefales før flere spill legges til. Spillrepoene kan da låse en versjon av motoren og beholde oversettelser, manifest, adapter og egne utgivelser.
