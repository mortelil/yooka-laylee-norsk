"""Kjør fra reporoten med spillmappen og Mono.Cecil.dll som argumenter."""
import hashlib, subprocess, sys, zipfile
from pathlib import Path

managed = Path(sys.argv[1])/'YookaLaylee64_Data/Managed'
cecil = Path(sys.argv[2]).resolve()
out = Path('dist')
out.mkdir(exist_ok=True)
subprocess.run(['mcs','-nostdlib','-noconfig',f'-r:{managed}/mscorlib.dll',
                f'-r:{managed}/UnityEngine.dll','-target:library','-out:dist/Norsk.dll','Norsk.cs'],check=True)
subprocess.run(['mcs',f'-r:{cecil}','-out:dist/Build.exe','Build.cs'],check=True)
package = out/'yooka-laylee-norsk-v0.2.0.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as z:
    for f in ['README.md','LICENSE','LICENSES/MIT.txt','LICENSES/CC0-1.0.txt',
              'requirements.txt','install.py','check.py','patch.py','Build.cs','Norsk.cs']:
        z.write(f)
    for f in sorted(Path('nb').glob('*.json')):
        z.write(f)
    for f in ['Build.exe','Norsk.dll']:
        z.write(out/f,f)
(out/'SHA256SUMS.txt').write_text(hashlib.sha256(package.read_bytes()).hexdigest()+'  '+package.name+'\n')
