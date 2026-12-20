# 🇳🇴 Yooka-Laylee – Norsk oversettelse

**[Last ned yooka-laylee-norsk-v0.2.0.zip](https://github.com/mortelil/yooka-laylee-norsk/releases/download/v0.2.0/yooka-laylee-norsk-v0.2.0.zip)** og velg Norsk bokmål eller English i språkmenyen uten omstart. Samme pakke brukes på alle plattformer nedenfor. GitHubs «Source code» er kildearkiver for bidragsytere.

Uoffisiell forhåndsutgave for Yooka-Laylee (2017), Steam 360830, Windows x64 bygg 5047809. Gjelder ikke Yooka-Replaylee. Alle 3 130 tekstfelt er gjennomgått. 2 942 norske endringer dekker blant annet menyer, dialog, quiz og arkadespill. 188 felt beholdes, inkludert navn, lyder, tomme felt og språkvalget English.

## Installasjon

1. Lukk spillet. Finn spillmappen i Steam via **Administrer → Bla gjennom lokale filer**. Velg mappen med YookaLaylee64.exe. Ta gjerne en ekstra kopi av YookaLaylee64_Data/Managed/Assembly-CSharp.dll utenfor spillmappen.
2. Bruker du [v0.1.0](https://github.com/mortelil/yooka-laylee-norsk/releases/tag/v0.1.0), kjør først den gamle pakkens `python patch.py avinstaller "/sti/til/text.en_gb"` med fila i YookaLaylee64_Data/StreamingAssets/AssetBundles. Ny installasjon krever originale filer.
3. Pakk ut ZIP-fila i en egen mappe og behold den. Du trenger Python 3.10+ med pip og venv, Mono 6 med kommandoen `mono` og Mono.Cecil 0.11.1 i Monos bibliotek eller ved siden av Build.exe. På Ubuntu kan du bruke mono-devel og libmono-cecil-private-cil. På SteamOS kan du bruke en eksisterende Distrobox med tilgang til spillmappen. På Windows må Mono være i PATH.
4. Åpne terminalen i utpakket mappe og erstatt eksempelstien med spillmappen.

**Linux og SteamOS**
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python install.py installer "/sti/til/YookaLaylee"
```

**Windows PowerShell**
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe install.py installer "C:\sti\til\YookaLaylee"
```

5. Vent på OK. Start spillet og gå til **Options → Language**. Gå helt til høyre for Norsk bokmål. Se etter «Språk». Velg English for å bytte tilbake. Norsk gjelder hele installasjonen og lagres i Managed/Norsk.valg. Spillmappen må være skrivbar.

## Avinstallering og feil

Lukk spillet og gjenta siste kommando med `avinstaller` i stedet for `installer` før oppdateringer. Behold Managed/Assembly-CSharp.dll.norsk.bak og Norsk.json fram til da. Verktøyet gjenoppretter spillkoden og fjerner norskpakken. Det endrer ingen lagringsfiler. Ved avinstallasjon brukes profilens vanlige språk.

Hvis norsk mangler, kontroller spillmappe, skrivetilgang og versjon. Steam kan ha erstattet spillkoden. Ved versjonsfeil, ta vare på sikkerhetskopiene og bruk Steams kontroll av spillfiler. Dette kan tilbakestille andre modder. Unngå å legge gammel spillkode over en nyere utgave. [Meld fra om manglende tegn eller andre feil](https://github.com/mortelil/yooka-laylee-norsk/issues/new/choose).

## Teststatus

Testet i en isolert kopi med Unity uten grafikk under Wine på SteamOS. Språkbytte, omstart, testprofil, innlasting av testlagring og avinstallasjon er kontrollert. Grafisk visning, fysisk kontroller, vanlig spilling, Steam Cloud, Windows og Steam Deck er ikke verifisert. Verktøyet endrer Assembly-CSharp.dll lokalt og kan kollidere med andre modder.

[Mono](https://github.com/mono/mono/blob/main/LICENSE) og [Mono.Cecil](https://github.com/jbevain/cecil/blob/master/LICENSE.txt) installeres separat.

## Rettigheter og bidrag

Rettighetene til originalspillet og originalteksten tilhører sine respektive rettighetshavere. Oversettelsen er en bearbeidelse. Egne verktøy har [MIT-lisens](LICENSES/MIT.txt). Egne rettigheter i tekstbidrag og dokumentasjon frigis under [CC0](LICENSES/CC0-1.0.txt) så langt mulig. Dette gir ingen ytterligere rettigheter til originalverket. Prosjektet leveres uten garanti og ansvar fraskrives så langt gjeldende lov tillater. Se [lisensoversikten](LICENSE) og [Steam-avtalen punkt 2.G](https://store.steampowered.com/subscriber_agreement/#2).

[UnityPy](https://github.com/K0lb3/UnityPy/blob/master/LICENSE) er MIT-lisensiert og installeres separat med sine avhengigheter. [Python](https://docs.python.org/3/license.html) installeres også separat. Ingen spillfiler eller tredjepartsbiblioteker er pakket med.

[Bidra og bygg selv](CONTRIBUTING.md) · [Språkguide](TRANSLATION_GUIDE.md) · [Endringer](CHANGELOG.md)
