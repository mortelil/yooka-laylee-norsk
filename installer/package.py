"""Prepare offline payload and translation ZIP; optionally build native GUI."""
from pathlib import Path
import argparse,io,hashlib,json,shutil,subprocess,sys,zipfile,importlib.metadata,tarfile
from fetch_inputs import fetch
from build_mod import build_mod
ROOT=Path(__file__).resolve().parent
VERSION='0.3.0'

def gui_notices(app, out):
    entries = fetch('gui-sources.lock.json')
    for item in entries:
        archive = ROOT/'inputs'/item['name']
        with tarfile.open(archive, 'r:gz') as tar:
            for member in tar.getmembers():
                parts = Path(member.name).parts
                if not member.isfile() or '..' in parts or Path(member.name).is_absolute():
                    continue
                leaf = parts[-1].lower()
                if any(word in leaf for word in ('license', 'copying', 'copyright')) or 'LICENSES' in parts:
                    if member.size > 2_000_000: continue
                    target = app/'licenses/Qt-sources'/member.name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(tar.extractfile(member).read())
    sourcekit = out/f'yooka-laylee-norsk-v{VERSION}-gui-kilder.zip'
    with zipfile.ZipFile(sourcekit, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in entries:
            z.write(ROOT/'inputs'/item['name'], item['name'], compress_type=zipfile.ZIP_STORED)
        z.write(ROOT/'gui-sources.lock.json', 'gui-sources.lock.json')
        for p in sorted((ROOT.parent/'mod').glob('*')):
            if p.is_file():z.write(p,'mod/'+p.name)
        for p in sorted((ROOT.parent/'nb').glob('*.json')):z.write(p,'nb/'+p.name)
        for name in ('LICENSE','MANUELL-INSTALLASJON.md','INSTALLASJON.md','README.md'):z.write(ROOT.parent/name,name)
        for p in sorted(ROOT.glob('*')):
            if p.suffix in ('.py', '.json', '.md', '.txt'):
                z.write(p, 'installer/'+p.name)
    (app/'licenses/Qt-INFO.txt').write_text(
        'Qt/PySide6 6.10.1 er inkludert som separate dynamiske biblioteker under LGPL-3.0. '
        'Lisensene ligger i Qt-sources/. Tilsvarende kildekode og byggeskript leveres ved siden av '
        'programnedlastingen i '+sourcekit.name+'. Bibliotekene kan erstattes i _internal/ '
        '(på Linux også under PySide6/Qt/lib). Det er tillatt å modifisere og undersøke programmet '
        'for å feilsøke egne endringer i disse bibliotekene. Se kildearkivenes README og byggedokumentasjon.\n',
        encoding='utf-8')
    shutil.copyfile(ROOT/'LICENSE.txt', app/'licenses/Installer-MIT.txt')

def sha(data):return hashlib.sha256(data).hexdigest()
def prepare():
    entries=fetch();bundle=ROOT/'bundle'
    if bundle.exists():shutil.rmtree(bundle)
    bundle.mkdir(parents=True)
    mod=build_mod()
    base={'schema':1,'id':'yooka-laylee','title':'Yooka-Laylee','version':VERSION,'build':'5047809','steam_id':'360830','steam_folder':'YookaLaylee','executable':'YookaLaylee64.exe','language_help':'Start spillet via Steam. Velg Options → Language og gå helt til høyre til Norsk bokmål.','variants':{}}
    for variant,exe,data,dll_hash,text_hash in [
        ('windows','YookaLaylee64.exe','YookaLaylee64_Data','bebe35ed89af3fac7e68b1adc7352eefc92ebd4ee633c580b63c7f88d2f5992f','3b8e4127e07ad3ac83ba087dde26122c4e334c608d681a383e0f0988c93171e6'),
        ('linux','YookaLaylee.x86_64','YookaLaylee_Data','f828f7ea7ad646ca37a73de4c9ea2d15fc633109130865e98eb2c14942876fd5','c8bf32df12bb497386cfb5fb2eac10aa334566121f1b4654f990a6741272fc8b')]:
        payload=bundle/variant/'payload';payload.mkdir(parents=True)
        m={'executable':exe,'payload_dir':variant+'/payload','game_checks':{data+'/Managed/Assembly-CSharp.dll':dll_hash,data+'/StreamingAssets/AssetBundles/text.en_gb':text_hash},'conflicts':['version.dll','dinput8.dll','dxgi.dll',data+'/Managed/Assembly-CSharp.dll.norsk.bak',data+'/Managed/Norsk.json',data+'/Managed/Norsk.dll',data+'/StreamingAssets/AssetBundles/text.nb_no'],'files':{}}
        def add(name,content,kind,**extra):
            target=payload/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(content)
            m['files'][name]={'sha256':sha(content),'kind':kind,**extra}
        archive='bepinex.zip' if variant=='windows' else 'BepInEx_linux_x64_5.4.23.6.zip'
        with zipfile.ZipFile(ROOT/'inputs'/archive) as z:
            assert z.testzip() is None
            for name in z.namelist():
                if name.endswith('/') or not (name.startswith('BepInEx/core/') or name in ('.doorstop_version','doorstop_config.ini','winhttp.dll','libdoorstop.so','run_bepinex.sh')):continue
                assert '..' not in Path(name).parts and not Path(name).is_absolute()
                content=z.read(name)
                if name=='run_bepinex.sh':
                    content=content.replace(b'# Final setup',b'# Yooka-Laylee Unity 5: use the Mono library supplied by the game.\nsh "$BASEDIR/BepInEx/native/prepare_mono.sh"\nexport LD_LIBRARY_PATH="$BASEDIR/BepInEx/native${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"\n\n# Final setup')
                add(name,content,'loader',**({'mode':0o755} if name.endswith('.sh') else {}))
        add('BepInEx/patchers/YookaNorskPatcher.dll',(mod/'NorskPatcher.dll').read_bytes(),'translation')
        add(data+'/Managed/YookaNorsk.dll',(mod/'YookaNorsk.dll').read_bytes(),'translation')
        add(data+'/Managed/yooka-nb.tsv',(mod/'yooka-nb.tsv').read_bytes(),'translation')
        required={'Preloader.Entrypoint':{'Assembly':'UnityEngine.dll','Type':'MonoBehaviour','Method':'.cctor'},'Chainloader':{'HideManagerGameObject':'true'}}
        cfg='[Preloader.Entrypoint]\nAssembly = UnityEngine.dll\nType = MonoBehaviour\nMethod = .cctor\n\n[Chainloader]\nHideManagerGameObject = true\n'
        add('BepInEx/config/BepInEx.cfg',cfg.encode(),'configuration',required=required)
        if variant=='linux':
            m['game_checks'][data+'/Mono/x86_64/libmono.so']='c6e30766baca6b13ecc733e41a48807b24a966efd79372a57eb83ad2b7f0db31'
            add('BepInEx/native/prepare_mono.sh',(ROOT.parent/'mod/prepare_mono.sh').read_bytes(),'loader')
            m.update(launch_title='Steam / native Linux',launch_command='sh ./run_bepinex.sh %command%',launch_help='Native Linux-utgave funnet. I Steam → Egenskaper → Generelt → Startalternativer: lim inn linja nedenfor hvis feltet er tomt. Ikke tving Proton. Behold egne valg og bruk bare én %command%. Programmet endrer ikke Steam-innstillingene.')
        else:
            m.update(launch_title='Steam / Proton',launch_command='WINEDLLOVERRIDES="winhttp=n,b" %command%',launch_help='Windows-utgave funnet. Bruk Proton på Linux. I Steam → Egenskaper → Generelt → Startalternativer: lim inn linja nedenfor hvis feltet er tomt. Behold egne valg og legg winhttp=n,b til eksisterende WINEDLLOVERRIDES. Bruk bare én %command%. Programmet endrer ikke Steam-innstillingene.')
        base['variants'][variant]=m
    (bundle/'game.json').write_text(json.dumps(base,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    for folder in ('licenses','sources'):(bundle/folder).mkdir()
    for item in entries:
        if item['name'].endswith('.txt'):shutil.copyfile(ROOT/'inputs'/item['name'],bundle/'licenses'/item['name'])
        if item['name'].endswith('-source.zip'):shutil.copyfile(ROOT/'inputs'/item['name'],bundle/'sources'/item['name'])
    shutil.copyfile(ROOT.parent/'LICENSE',bundle/'licenses/Translation.txt')
    (bundle/'THIRD-PARTY-NOTICES.txt').write_text('BepInEx 5.4.23.6 og biblioteker: se licenses/. UnityDoorstop 4.6.0: LGPL-2.1, komplett oppstrøms kildearkiv i sources/.\nDisse komponentene beholder sine egne lisenser og er ikke underlagt oversettelsens distribusjonsvilkår.\n\n'+json.dumps(entries,indent=2)+'\n',encoding='utf-8')
    out=ROOT.parent/'dist';out.mkdir(exist_ok=True)
    with zipfile.ZipFile(out/f'yooka-laylee-norsk-v{VERSION}-kun-oversettelsen.zip','w',zipfile.ZIP_DEFLATED) as z:
        for variant,m in base['variants'].items():
            folder='Windows-Proton' if variant=='windows' else 'Linux-native'
            for name,meta in m['files'].items():
                if meta['kind']=='translation':z.writestr(folder+'/'+name,(bundle/m['payload_dir']/name).read_bytes())
            # Native loader configuration is supplied separately; do not replace existing BepInEx blindly.
            if variant=='linux':
                for name in ('run_bepinex.sh','BepInEx/native/prepare_mono.sh'):
                    z.writestr('Linux-oppsett/'+name,(bundle/m['payload_dir']/name).read_bytes())
        z.writestr('LESMEG.md',(ROOT.parent/'MANUELL-INSTALLASJON.md').read_bytes())
        z.writestr('LICENSE',(ROOT.parent/'LICENSE').read_bytes())
        for name in ('BepInEx-MIT.txt','Doorstop-LGPL-2.1.txt'):
            z.writestr('licenses/'+name,(ROOT/'inputs'/name).read_bytes())
        z.writestr('THIRD-PARTY-NOTICES.txt','Linux-oppsett/run_bepinex.sh er BepInEx/UnityDoorstop sitt oppstartsskript med Yooka-Laylee-tilpasning. Full skriptkilde følger med. Se licenses/ for tredjepartsvilkårene; oversettelsens distribusjonsbegrensninger gjelder ikke denne koden. Oppstrøms: https://github.com/BepInEx/BepInEx/releases/tag/v5.4.23.6\n')
    print('Kontrollert 2942 tekster. Pakker for Windows/Proton og native Linux klare.')
    return bundle,out

def build():
    bundle,out=prepare()
    spec = ROOT/'Spill-pa-norsk.spec'
    spec.write_text(f"""a = Analysis([{str(ROOT/'app.py')!r}], pathex=[{str(ROOT)!r}], binaries=[], datas=[({str(bundle)!r}, 'bundle')], hiddenimports=[], excludes=['PySide6.QtQml', 'PySide6.QtQuick', 'PySide6.QtPdf', 'PySide6.QtVirtualKeyboard'])
# Widgets-only UI: discard optional plugins that pull in unrelated Qt modules.
blocked = ('qt6qml', 'qt6quick', 'qt6virtualkeyboard', 'qt6pdf', 'qvirtualkeyboard', 'qpdf')
a.binaries = [entry for entry in a.binaries if not any(x in entry[0].lower() for x in blocked)]
a.datas = [entry for entry in a.datas if not any(x in entry[0].lower() for x in blocked)]
# Use host desktop libraries on Linux; do not redistribute arbitrary distro libraries.
import sys
if sys.platform.startswith('linux'):
    a.binaries = [e for e in a.binaries if not e[1].startswith(('/lib/', '/usr/lib/')) or 'libpython' in e[0] or e[2] == 'EXTENSION']
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='Spill-pa-norsk', debug=False, strip=False, upx=False, console=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='YookaLaylee-Norsk')
""", encoding='utf-8')
    subprocess.run([sys.executable,'-m','PyInstaller','--noconfirm','--clean','--distpath',str(ROOT/'native'),'--workpath',str(ROOT/'build'),str(spec)],check=True)
    app=ROOT/'native/YookaLaylee-Norsk'
    # Distribution/source material outside the executable for easy access and replacement.
    shutil.copytree(bundle/'licenses',app/'licenses',dirs_exist_ok=True)
    shutil.copytree(bundle/'sources',app/'sources',dirs_exist_ok=True)
    shutil.copyfile(bundle/'THIRD-PARTY-NOTICES.txt',app/'THIRD-PARTY-NOTICES.txt')
    shutil.copyfile(ROOT/'BRUK.md',app/'LES-MEG.md')
    # Include Python/Qt/runtime notices supplied by their wheels.
    for package in ('PySide6','PySide6_Essentials','shiboken6','psutil','pyinstaller'):
        dist=importlib.metadata.distribution(package)
        for f in dist.files or []:
            if any('license' in part.lower() or 'copying' in part.lower() for part in f.parts) and dist.locate_file(f).is_file():
                target=app/'licenses'/package/str(f).replace('../','')
                target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(dist.locate_file(f),target)
    import sysconfig
    license=Path(sysconfig.get_path('stdlib'))/'LICENSE.txt'
    if license.exists():shutil.copyfile(license,app/'licenses/Python.txt')
    gui_notices(app, out)
    for required in ('Python-3.12-LICENSE.txt','OpenSSL-3.0-LICENSE.txt','OpenSSL-3.5-LICENSE.txt','BepInEx-MIT.txt','Doorstop-LGPL-2.1.txt','Installer-MIT.txt','Qt-INFO.txt'):
        assert (app/'licenses'/required).is_file(), 'Mangler lisens: '+required
    platform='windows-x64' if sys.platform=='win32' else 'linux-x64'
    ext='zip' if sys.platform=='win32' else 'gztar'
    shutil.make_archive(str(out/f'yooka-laylee-norsk-v{VERSION}-{platform}'),ext,root_dir=app.parent,base_dir=app.name)
    files=sorted(p for p in out.iterdir() if p.suffix in ('.zip','.gz'))
    (out/'SHA256SUMS.txt').write_text(''.join(f'{sha(p.read_bytes())}  {p.name}\n' for p in files),encoding='utf-8')
    print('Ferdig:',platform)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--build',action='store_true');args=parser.parse_args()
    build() if args.build else prepare()
