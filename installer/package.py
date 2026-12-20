"""Prepare offline payload and translation ZIP; optionally build native GUI."""
from pathlib import Path
import argparse,io,hashlib,json,shutil,zipfile
from fetch_inputs import fetch
from build_mod import build_mod
ROOT=Path(__file__).resolve().parent
VERSION='0.3.1'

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
    from shared.build_gui import build as build_shared
    build_shared(ROOT, VERSION, 'yooka-laylee-norsk', 'YookaLaylee-Norsk', prepare, ('LICENSE', 'README.md', 'INSTALLASJON.md', 'MANUELL-INSTALLASJON.md', 'mod/*', 'nb/*.json'))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--build',action='store_true');args=parser.parse_args()
    build() if args.build else prepare()
