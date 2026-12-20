"""Bygg og test fra egen kopi av språkfila."""
from pathlib import Path
import hashlib, json, re, subprocess, sys, tempfile, zipfile
import UnityPy

SHA = '3b8e4127e07ad3ac83ba087dde26122c4e334c608d681a383e0f0988c93171e6'
NAME = 'yooka-laylee-norsk-v0.1.0.zip'
codes = re.compile(r'\r\n|[\r\n]|\\[rn]|\[[^\]\n]+\]|<[^>\n]+>|\{[^{}]*\}|%[0-9$]*[dsif]|%\d+')

def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError('Duplisert tekst-ID')
    return dict(items)

def read(raw):
    game = UnityPy.load(raw)
    trees = [o.read_typetree() for o in game.objects if o.type.name == 'MonoBehaviour']
    return unique([(t['m_Name'],t['data']) for t in trees])

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(sys.argv[1]).read_bytes()
check(hashlib.sha256(raw).hexdigest() == SHA, 'Feil spillversjon')
expected = read(raw)
edits = {p.stem:json.loads(p.read_text(encoding='utf8'),object_pairs_hook=unique)
         for p in sorted(Path('nb').glob('*.json'))}
check(edits.keys()==expected.keys(),'Tekstgrupper')
skip = Path('uendret.tsv').read_text(encoding='utf8').splitlines()
missing = []
for group, texts in expected.items():
    rows = edits[group]
    check(list(rows)==[str(i) for i in range(len(texts)) if str(i) in rows],group)
    for i,source in enumerate(texts):
        if str(i) not in rows:
            missing.append(f'{group}\t{i}')
            continue
        v = rows[str(i)]
        check(source and isinstance(v,str) and v.strip() and v!=source and
              not re.search('[\\x00\\ufffd\\u00ad\\u200b]',v) and
              codes.findall(v)==codes.findall(source), (group,i))
        if len(v) > len(source)*1.5+10:
            print('Kontroller lengde',group,i,len(source),len(v))
        texts[i] = v
check(sorted(skip)==sorted(missing),'Uventede uendrede felt')
check(set('æøåÆØÅ')<=set(''.join(''.join(d.values()) for d in edits.values())),'Norske tegn')
out = Path('dist')
out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=out) as folder:
    root = Path(folder)
    package = root/NAME
    files = ['patch.py','requirements.txt','LESMEG.txt','LICENSE','LICENSES/CC0-1.0.txt','LICENSES/MIT.txt']
    with zipfile.ZipFile(package,'w') as z:
        for name in files:
            z.writestr(zipfile.ZipInfo(name),Path(name).read_bytes(),zipfile.ZIP_DEFLATED)
        z.writestr(zipfile.ZipInfo('endringer.json'),json.dumps(dict(original=SHA,edits=edits),ensure_ascii=False).encode(),zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(package) as z:
        check(z.testzip() is None,'ZIP')
        z.extractall(root)
    target = root/'text.en_gb'
    target.write_bytes(raw)
    def run(action):
        subprocess.run([sys.executable,'patch.py',action,target.name],cwd=root,check=True)
    run('installer')
    check(read(target.read_bytes())==expected,'Gjenlesing')
    run('avinstaller')
    check(target.read_bytes()==raw,'Tilbakeføring')
    package.replace(out/NAME)
digest = hashlib.sha256((out/NAME).read_bytes()).hexdigest()
(out/'SHA256SUMS.txt').write_bytes(f'{digest}  {NAME}\n'.encode())
print(sum(map(len,edits.values())),'oversatt,',len(skip),'uendret. Pakke og tilbakeføring OK.')
