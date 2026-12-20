# Felles installatør – v0.3.1

Kontrollert 21. desember 2026:

- Fellesmotoren har 43 automatiske tester for filkontroll, installasjon, fjerning, tilbakeføring, genererte språkfiler, varianter og GUI.
- Installert med tidligere motor, kontrollert og reinstallert med fellesmotoren, deretter fjernet i en isolert kopi av spillets kontrollerte filer. Originalfilene var uendret, og BepInEx ble beholdt.
- Felleskoden er låst som Git-submodul; spillerne får fortsatt en komplett offline-pakke og en separat ZIP med kun oversettelsen.

Tidligere testing av selve språktillegget og plattformbegrensninger er dokumentert nedenfor.

# Teststatus – Yooka-Laylee v0.3.0

Kontrollert lokalt 20. desember 2026:

- 44 automatiske tester: installasjon, oppdatering, fjerning, tilbakeføring, fremmede filer, lenker, låser, GUI, Windows/native-variantvalg, bevaring av konfigurasjon, skriptrettigheter og idempotent native bibliotekalias (også ved mellomrom i stien).
- Steam-søket fant den installerte native Linux-utgaven, bygg 5047809. Assembly-CSharp.dll, engelske tekster og libmono.so matcher adapterens kontrollsummer.
- Native installasjon, reinstallasjon og fjerning er kontrollert i midlertidig mappe. Originalfilene var uendret og run_bepinex.sh ble kjørbar.
- Kjørt native Linux med BepInEx 5.4.23.6 i separat testmappe og XDG_CONFIG_HOME. Testplugin kontrollerte 3130 felt i alle 11 tekstgrupper, hvorav 2942 er oversatt. Norsk → engelsk ga originaltabellene tilbake. Språkmenyen viste «< Norsk bokmål» og husket det virtuelle språkvalget.
- Kompatibilitetsfeilen i MonoMod ble løst med et lokalt alias til spillets egen Mono-runtime, uten endringer i biblioteker eller originale spillfiler.
- Testkopien har Steam-integrasjon og musestyring deaktivert i minnet for isolasjon. Dette er ikke en vanlig spilløkt gjennom Steam.

GitHub Actions kjører testene og bygger og starter den ferdige GUI-appen på Windows og Linux før publisering. Windows/Proton-spillet er ikke kjørt lokalt i denne runden; adapteren bruker de tidligere kontrollerte v0.2.0-hashverdiene og samme språkvalglogikk. Full spilløkt og fysisk Steam Deck gjenstår.
