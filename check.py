import json,re,sys
from pathlib import Path
import UnityPy
from patch import translate

b=Path(sys.argv[1])/'YookaLaylee64_Data/StreamingAssets/AssetBundles'
def tables(data):
    game=UnityPy.load(data)
    rows=[o.read_typetree() for o in game.objects if o.type.name=='MonoBehaviour']
    return {t['m_Name']:t['data'] for t in rows}
raw=(b/'text.en_gb').read_bytes()
en=tables(raw)
nb=tables((b/'text.nb_no').read_bytes())
edits={p.stem:json.loads(p.read_bytes()) for p in Path('nb').glob('*.json')}
del edits['Frontend']['10']
codes=re.compile(r'\r\n|[\r\n]|\\[rn]|\[[^\]\n]+\]|<[^>\n]+>|\{[^{}]*\}|%[0-9$]*[dsif]|%\d+')
assert en.keys()==nb.keys()==edits.keys()
for k,rows in en.items():
    for i,(x,y) in enumerate(zip(rows,nb[k],strict=True)):
        assert y==edits[k].get(str(i),x) and codes.findall(x)==codes.findall(y),(k,i)
assert set('æøåÆØÅ')<=set(''.join(map(''.join,nb.values())))
print(sum(map(len,nb.values())),sum(map(len,edits.values())))
del edits['Frontend']['2']
assert tables(translate(raw,edits))['Frontend'][2]=='Language'
print('Fallback OK')
