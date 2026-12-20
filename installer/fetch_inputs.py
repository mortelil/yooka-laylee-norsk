"""Download pinned public build inputs. Never run by the player."""
from pathlib import Path
import hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parent

def fetch(lock='inputs.lock.json'):
    entries=json.loads((ROOT/lock).read_text(encoding='utf-8'))
    cache=ROOT/'inputs'; cache.mkdir(exist_ok=True)
    for item in entries:
        p=cache/item['name']
        if not p.exists():
            with urllib.request.urlopen(item['url'], timeout=90) as r:
                content=r.read()
            if hashlib.sha256(content).hexdigest()!=item['sha256']:
                raise ValueError('Feil sjekksum: '+item['name'])
            p.write_bytes(content)
        if hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:
            raise ValueError('Feil sjekksum: '+item['name'])
    return entries

if __name__=='__main__':
    print('Kontrollert',len(fetch()),'byggeinnganger')
