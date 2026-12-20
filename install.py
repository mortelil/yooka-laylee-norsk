import argparse, json, os, subprocess, tempfile
from pathlib import Path
from patch import digest, replace, translate

root = Path(__file__).resolve().parent
original = 'bebe35ed89af3fac7e68b1adc7352eefc92ebd4ee633c580b63c7f88d2f5992f'
english = '3b8e4127e07ad3ac83ba087dde26122c4e334c608d681a383e0f0988c93171e6'
parser = argparse.ArgumentParser()
parser.add_argument('action', choices=['installer','avinstaller'])
parser.add_argument('game',type=Path)
args = parser.parse_args()
data = args.game.resolve()/'YookaLaylee64_Data'
m = data/'Managed'
b = data/'StreamingAssets/AssetBundles'
dll = m/'Assembly-CSharp.dll'
backup = m/'Assembly-CSharp.dll.norsk.bak'
receipt = m/'Norsk.json'
flag = m/'Norsk.valg'
helper = m/'Norsk.dll'
bundle = b/'text.nb_no'
en = b/'text.en_gb'
extras = [backup,receipt,helper,bundle,flag]
if any(p.is_symlink() for p in extras+[dll,en,m,b,data,b.parent]):
    parser.error('Symbolsk lenke i installasjonen')
current = dll.read_bytes()
if args.action=='installer':
    raw = en.read_bytes()
    if digest(raw)!=english or digest(current)!=original or any(p.exists() for p in extras):
        parser.error('Krever ren versjon 5047809. Fjern gammel patch først.')
    edits = {p.stem:json.loads(p.read_bytes()) for p in (root/'nb').glob('*.json')}
    edits['Frontend'].pop('10',None)
    result = translate(raw,edits)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)/'new.dll'
        subprocess.run([os.getenv('MONO','mono'),'Build.exe',dll,out],cwd=root,check=True)
        new = out.read_bytes()
    lib = (root/'Norsk.dll').read_bytes()
    created = []
    try:
        for p,v in [(backup,current),(bundle,result),(helper,lib),
                    (receipt,json.dumps(list(map(digest,[new,result,lib]))).encode())]:
            with p.open('xb') as f:
                created.append(p)
                f.write(v)
            if p.read_bytes()!=v: raise IOError(p)
        if current!=dll.read_bytes(): raise IOError(dll)
        replace(dll,new)
    except Exception:
        for p in created: p.unlink()
        raise
else:
    old = backup.read_bytes()
    if (digest(old)!=original or json.loads(receipt.read_bytes())!=
        [digest(current),digest(bundle.read_bytes()),digest(helper.read_bytes())]
        or (flag.exists() and flag.read_bytes()!=b'nb_no')):
        parser.error('Endrede filer. Avbryter.')
    replace(dll,old)
    for p in extras: p.unlink(missing_ok=True)
print('OK',args.action)
