"""Build our managed mod using public .NET 3.5 reference assemblies, never game files."""
from pathlib import Path
import subprocess,json,zipfile,base64
ROOT=Path(__file__).resolve().parent

def build_mod():
    work=ROOT/'build/mod';work.mkdir(parents=True,exist_ok=True)
    refs=work/'refs';refs.mkdir(exist_ok=True)
    with zipfile.ZipFile(ROOT/'inputs/net35.nupkg') as z:
        for name in ('mscorlib.dll','System.dll','System.Core.dll'):
            (refs/name).write_bytes(z.read('build/.NETFramework/v3.5/'+name))
    with zipfile.ZipFile(ROOT/'inputs/bepinex.zip') as z:
        for name in ('BepInEx.dll','Mono.Cecil.dll'):(refs/name).write_bytes(z.read('BepInEx/core/'+name))
    lines=subprocess.check_output(['dotnet','--list-sdks'],text=True).splitlines()
    lines=[line for line in lines if line.startswith('8.')]
    if not lines:raise RuntimeError('Installer .NET SDK 8 for å bygge modden.')
    version,folder=lines[-1].split(' ',1)
    csc=Path(folder.strip('[]'))/version/'Roslyn/bincore/csc.dll'
    for name in ('YookaNorsk','NorskPatcher'):
        subprocess.run(['dotnet',str(csc),'-nologo','-deterministic','-nostdlib','-target:library',f'-pathmap:{ROOT.parent}=/_src',f'-out:{work/name}.dll']+['-r:'+str(p) for p in sorted(refs.glob('*.dll'))]+[str(ROOT.parent/'mod'/f'{name}.cs')],check=True)
    rows=[]
    for p in sorted((ROOT.parent/'nb').glob('*.json')):
        for index,text in json.loads(p.read_text(encoding='utf-8')).items():
            if p.stem=='Frontend' and index=='10':continue
            rows.append(base64.b64encode(p.stem.encode()).decode()+'\t'+index+'\t'+base64.b64encode(text.encode()).decode())
    assert len(rows)==2942
    (work/'yooka-nb.tsv').write_text('\n'.join(rows)+'\n',encoding='utf-8')
    return work
