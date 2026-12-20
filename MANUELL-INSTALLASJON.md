# Yooka-Laylee – kun oversettelsen

**Vi anbefaler [den grafiske installatøren](https://github.com/mortelil/yooka-laylee-norsk/blob/main/INSTALLASJON.md).** Den inkluderer riktig BepInEx og kontrollerer spillutgaven. Denne ZIP-en er for deg som allerede har BepInEx 5.4.23.6 x64 for Unity Mono. Python og Mono-verktøy trengs ikke.

Gjelder originalspillet fra 2017, Steam-bygg 5047809, Windows x64/Proton og native Linux x64. Ikke Yooka-Replaylee eller 32-bit-utgaven.

1. Lukk spillet. Finn spillmappa i Steam: høyreklikk spillet → **Behandle → Bla igjennom lokale filer**.
2. Hvis du bruker v0.1.0/v0.2.0, avinstaller først med den gamle pakken. Ikke slett sikkerhetskopier eller legg gamle spillfiler over nyere. Den nye metoden krever original Assembly-CSharp.dll og text.en_gb.
3. Kopier **innholdet** av `Windows-Proton` til mappa med `YookaLaylee64.exe`, eller innholdet av `Linux-native` til mappa med `YookaLaylee.x86_64`. Behold eksisterende BepInEx og andre modder. Stopp ved ukjente filkonflikter.
4. I `BepInEx/config/BepInEx.cfg`: sett følgende verdier under de eksisterende seksjonene (ikke legg til dupliserte seksjoner). Behold andre innstillinger.

```ini
[Preloader.Entrypoint]
Assembly = UnityEngine.dll
Type = MonoBehaviour
Method = .cctor

[Chainloader]
HideManagerGameObject = true
```

## Oppstart

**Windows:** Start som vanlig fra Steam.

**Windows-utgaven på Linux/Proton:** I Steam → Egenskaper → Generelt → Startalternativer, bruk `WINEDLLOVERRIDES="winhttp=n,b" %command%` hvis feltet er tomt. Har du egne valg, legg `winhttp=n,b` til eksisterende WINEDLLOVERRIDES og behold én `%command%`.

**Native Linux:** Du trenger Linux-utgaven av BepInEx 5.4.23.6 x64. `Linux-oppsett` inneholder oppstartsskriptet med Yooka-Laylee-tilpasningen og et lite hjelpeskript som gjør spillets eget Mono-bibliotek tilgjengelig under navnet modlasteren forventer. Ta vare på ditt eksisterende `run_bepinex.sh` hvis du har tilpasset det, og sammenlign før du kopierer disse filene til spillmappa. Gjør `run_bepinex.sh` kjørbar i filbehandlerens egenskaper. Bruk `sh ./run_bepinex.sh %command%` i Steam-startalternativene hvis feltet er tomt. Ikke tving Proton for native-utgaven.

## Velg norsk og fjern oversettelsen

Åpne **Options → Language**, gå helt til høyre og velg **Norsk bokmål**. Velg English for å bytte tilbake. Valget lagres i spillutgavens `Managed/Norsk.valg` og gjelder hele installasjonen. Spillmappa må være skrivbar.

For å fjerne norsk: lukk spillet og fjern bare `BepInEx/patchers/YookaNorskPatcher.dll`, samt `YookaNorsk.dll` og `yooka-nb.tsv` fra den aktuelle `Managed`-mappa. Velg engelsk før fjerning hvis du ikke vil huske norsk ved reinstallasjon. BepInEx og øvrige modder beholdes. Originale spillfiler er ikke endret av denne utgaven.
