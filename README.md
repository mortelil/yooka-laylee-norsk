# 🇳🇴 Yooka-Laylee – Norsk oversettelse

**[Last ned yooka-laylee-norsk-v0.1.0.zip](https://github.com/mortelil/yooka-laylee-norsk/releases/tag/v0.1.0)** under «Assets». Pakken gir norsk bokmål i menyer, dialog, quiz og arkadespill. GitHubs «Source code» er kildearkiver for bidragsytere.

Dette er en uoffisiell forhåndsutgave for [Yooka-Laylee fra 2017](https://www.playtonicgames.com/game/yooka-laylee/), Steam-app 360830. Den gjelder ikke Yooka-Replaylee. Alle 3130 felt i språkfila er gjennomgått og korrekturlest. 2943 er oversatt, 183 beholdes blant annet for navn, tall og lyder, og fire var tomme.

## Passer pakken til min utgave?

Testet på en lokal kopi fra Steam-bygg 5047809 under Linux. Verktøyet godtar bare en identisk britisk-engelsk språkfil. SHA-256 er `3b8e4127e07ad3ac83ba087dde26122c4e334c608d681a383e0f0988c93171e6`.

Installasjon, gjenlesing og avinstallasjon er filtestet. Spillet er ikke prøvespilt. Tekstbredde, spesialtegn, knappeikoner, replikktempo og quizfasit må sjekkes i spillet. SteamOS, Steam Deck og Windows kan prøve samme pakke hvis fila stemmer. Disse fremgangsmåtene er ikke testet direkte på enhetene. Andre utgaver er ikke verifisert.

## Slik spiller du på norsk

1. Lukk spillet. Last ned zip-fila over og pakk den ut i en egen skrivbar mappe. Behold mappa til avinstallasjon. Du trenger Python 3 med venv og pip, samt nett ved første oppsett. Filtesten brukte Python 3.14.
2. Finn spillet i Steam-biblioteket. Høyreklikk eller bruk tannhjulet, velg **Administrer → Bla gjennom lokale filer**. I den kontrollerte kopien ligger fila under `YookaLaylee64_Data/StreamingAssets/AssetBundles/text.en_gb` fra spillmappa. På andre systemer kan du søke etter `text.en_gb` i spillmappa. Bruk hele filstien i kommandoene. Ta gjerne en ekstra kopi av fila utenfor spillmappa. Verktøyet sikkerhetskopierer den automatisk og rører ingen lagringsfiler.
3. Åpne en terminal i den utpakkede mappa. Velg én kommandoblokk under og bytt ut eksempelstien. På SteamOS kan du bruke skrivebordsmodus og en eksisterende Distrobox med Python og tilgang til spillmappa. Systempartisjonen trenger ingen endringer.
4. Vent på `OK`. Start spillet og velg engelsk dersom et annet språk er aktivt. Patchen erstatter det engelske språksporet. Se etter «Innstillinger» i hovedmenyen og «Norsk bokmål» under språk.

**Linux og SteamOS**
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python patch.py installer "/sti/til/text.en_gb"
```

**Windows, PowerShell med Python-startprogrammet**
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe patch.py installer "C:\sti\til\text.en_gb"
```

## Avinstallering, oppdatering og feil

Lukk spillet. Kjør siste kommando fra samme mappe med `avinstaller` i stedet for `installer`. Behold `text.en_gb.nb.bak` og `text.en_gb.nb.sha256` ved siden av språkfila til verktøyet har gjenopprettet originalen. Avinstaller før en oppdatering og installer så den nye pakken.

Hvis teksten er engelsk, kontroller språkvalg og spillmappe og start spillet på nytt. En Steam-oppdatering kan ha erstattet fila. Ved versjonsfeil eller ødelagt kopi, ta vare på sikkerhetskopiene utenfor spillmappa. Bruk Steams kontroll av spillfiler for å hente riktig original. Det kan også tilbakestille andre modifikasjoner. Ikke legg en gammel språkfil over en nyere versjon. Ved manglende bokstaver eller andre feil, [meld fra her](https://github.com/mortelil/yooka-laylee-norsk/issues/new/choose).

## Rettigheter og bidrag

Rettighetene til originalspillet og originalteksten tilhører sine respektive rettighetshavere. Oversettelsen er en bearbeidelse. Egne verktøy har [MIT-lisens](LICENSES/MIT.txt). Egne rettigheter i tekstbidrag og dokumentasjon frigis under [CC0](LICENSES/CC0-1.0.txt) så langt mulig. Dette gir ingen ytterligere rettigheter til originalverket. Prosjektet leveres uten garanti og ansvar fraskrives så langt gjeldende lov tillater. Se [lisensoversikten](LICENSE) og [Steam-avtalen punkt 2.G](https://store.steampowered.com/subscriber_agreement/#2).

[UnityPy](https://github.com/K0lb3/UnityPy/blob/master/LICENSE) er MIT-lisensiert og installeres separat med sine avhengigheter. [Python](https://docs.python.org/3/license.html) installeres også separat. Ingen spillfiler eller tredjepartsbiblioteker er pakket med.

[Bidra og bygg selv](CONTRIBUTING.md) · [Språkguide](TRANSLATION_GUIDE.md) · [Endringer](CHANGELOG.md)
