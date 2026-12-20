# Installer norsk i Yooka-Laylee

1. Lukk spillet. Finn spillmappen i Steam via **Administrer → Bla gjennom lokale filer**. Velg mappen med YookaLaylee64.exe. Ta gjerne en ekstra kopi av YookaLaylee64_Data/Managed/Assembly-CSharp.dll utenfor spillmappen.
2. Pakk ut ZIP-fila i en egen mappe og behold den. Du trenger Python 3.10+ med pip og venv, Mono 6 med kommandoen `mono` og Mono.Cecil 0.11.1 i Monos bibliotek eller ved siden av Build.exe. På Ubuntu kan du bruke mono-devel og libmono-cecil-private-cil. På SteamOS kan du bruke en eksisterende Distrobox med tilgang til spillmappen. På Windows må Mono være i PATH.
3. Åpne terminalen i utpakket mappe og erstatt eksempelstien med spillmappen.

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

4. Vent på OK. Start spillet og gå til **Options → Language**. Gå helt til høyre for Norsk bokmål. Se etter «Språk». Velg English for å bytte tilbake. Norsk gjelder hele installasjonen og lagres i Managed/Norsk.valg. Spillmappen må være skrivbar.

## Avinstallering og feil

Lukk spillet og gjenta siste kommando med `avinstaller` i stedet for `installer` før oppdateringer. Behold Managed/Assembly-CSharp.dll.norsk.bak og Norsk.json fram til da. Verktøyet gjenoppretter spillkoden og fjerner norskpakken. Det endrer ingen lagringsfiler. Ved avinstallasjon brukes profilens vanlige språk.

Hvis norsk mangler, kontroller spillmappe, skrivetilgang og versjon. Steam kan ha erstattet spillkoden. Ved versjonsfeil, ta vare på sikkerhetskopiene og bruk Steams kontroll av spillfiler. Dette kan tilbakestille andre modder. Unngå å legge gammel spillkode over en nyere utgave. [Meld fra om manglende tegn eller andre feil](https://github.com/mortelil/yooka-laylee-norsk/issues/new/choose).
