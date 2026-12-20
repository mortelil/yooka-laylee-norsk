# Yooka-Laylee på norsk – grafisk installatør v0.3.0

Vi anbefaler installatøren. Den inkluderer BepInEx og oversettelsen og finner riktig oppsett for spillet ditt. Ingen Python, Mono-verktøy eller terminal er nødvendig.

[Windows](https://github.com/mortelil/yooka-laylee-norsk/releases/download/v0.3.0/yooka-laylee-norsk-v0.3.0-windows-x64.zip) · [Linux](https://github.com/mortelil/yooka-laylee-norsk/releases/download/v0.3.0/yooka-laylee-norsk-v0.3.0-linux-x64.tar.gz)

Gjelder originalspillet fra 2017, Steam-bygg **5047809**, Windows x64 / Proton og **native Linux x64**. Ikke Yooka-Replaylee eller 32-bit-utgaven. Linux-installatøren støtter begge spillutgavene.

## Installer

1. Last ned pakken for operativsystemet ditt. Pakk ut hele mappa **YookaLaylee-Norsk**.
2. Lukk spillet. Åpne **Spill-pa-norsk.exe** på Windows eller **Spill-pa-norsk** på Linux. Behold alle filene i programmappa samlet.
3. Installatøren finner Steam-spillet. Hvis du må velge mappe selv: høyreklikk spillet i Steam → **Behandle → Bla igjennom lokale filer**. Windows/Proton har `YookaLaylee64.exe`; native Linux har `YookaLaylee.x86_64`.
4. Vent på filkontrollen, kryss av for at spillet er lukket og trykk **Installer norsk**.
5. På Linux: følg oppstartsveiledningen som vises for den gjenkjente spillutgaven. Se nedenfor.
6. Start fra Steam. Åpne **Options → Language**, gå helt til høyre og velg **Norsk bokmål**. Velg English for å bytte tilbake.

Linux-installatøren krever glibc 2.35 eller nyere og systembiblioteker for Qt/X11 eller Wayland. Native Linux-støtte gjelder x64. Steam Deck er ikke fysisk testet.

## Oppstart på Linux

I Steam → **Egenskaper → Generelt → Startalternativer**, lim inn linja som installatøren viser hvis feltet er tomt:

- **Native Linux:** `sh ./run_bepinex.sh %command%`. Ikke tving Proton. Oppstartsskriptet bruker Mono-biblioteket som allerede følger med spillet. Ingen nye systempakker kreves av denne tilpasningen.
- **Windows / Proton:** `WINEDLLOVERRIDES="winhttp=n,b" %command%`. Bruk Windows-utgaven gjennom Proton.

Har du egne startalternativer, behold dem. For Proton legges `winhttp=n,b` til eksisterende WINEDLLOVERRIDES. Ikke legg til en ny `%command%`. Programmet endrer ikke Steam-konfigurasjonen.

## Fra en eldre oversettelse eller med andre modder

**v0.1.0/v0.2.0 må avinstalleres med den gamle pakken først.** De endret originale spillfiler; denne utgaven laster norsk i minnet. Behold gamle sikkerhetskopier til avinstalleringen er ferdig. Ikke legg eldre spillfiler over en nyere spillutgave. [Tidligere installasjonsveiledning](https://github.com/mortelil/yooka-laylee-norsk/blob/v0.2.0/INSTALLASJON.md).

Eksisterende BepInEx-filer må passe med det testede oppsettet. Fremmede filer eller andre oppstartsinnstillinger blir ikke overskrevet. Du får en forklaring hvis noe må avklares. For eksisterende oppsett finnes [kun oversettelsen og manuell veiledning](https://github.com/mortelil/yooka-laylee-norsk/blob/main/MANUELL-INSTALLASJON.md).

Fjern norsk før du bytter mellom native Linux og Windows/Proton. Ikke bland de to spillutgavene eller modlasterne i samme mappe.

## Oppdater og fjern

Åpne installatøren igjen, kontroller spillmappa og velg **Oppdater norsk** eller **Fjern norsk**. Bare de registrerte og uendrede språkfilene fjernes. Originalfiler, BepInEx, andre modder og lagrede spill beholdes.

Norsk språkvalg lagres i den aktuelle spillutgavens `Managed/Norsk.valg` og gjelder hele installasjonen. Velg engelsk før fjerning hvis du ikke ønsker å huske norsk ved reinstallasjon. Spillmappa må være skrivbar.

Vanlige skrivefeil rulles tilbake. Ved strømbrudd eller tvungen avslutning beholdes lås og gjenopprettingskopier i `.spill-pa-norsk`; kontakt prosjektet før du fjerner dem.

## Lisenser og kilder

Se `licenses/`, `sources/` og `THIRD-PARTY-NOTICES.txt` i pakken. Tredjepartsbibliotekene beholder egne lisenser. UnityDoorstop-kilder følger med; installatør-, mod- og Qt/PySide6-kilder ligger i den separate `gui-kilder.zip`, som ikke trengs for installasjon.
