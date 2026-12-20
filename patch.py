"""Bruk python patch.py installer|avinstaller sti/til/text.en_gb"""
import argparse, hashlib, json, os, tempfile, shutil
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def replace(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        f.write(data)
    try:
        shutil.copymode(path, tmp)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)

def translate(raw, edits):
    import UnityPy
    game = UnityPy.load(raw)
    expected = {}
    for obj in game.objects:
        if obj.type.name != 'MonoBehaviour':
            continue
        tree = obj.read_typetree()
        name = tree['m_Name']
        for index, value in edits.get(name, {}).items():
            tree['data'][int(index)] = value
        expected[name] = tree['data']
        obj.save_typetree(tree)
    if edits.keys() - expected.keys():
        raise ValueError('Ukjent tekstgruppe')
    result = next(iter(game.files.values())).save(packer='original')
    check = UnityPy.load(result)
    trees = [o.read_typetree() for o in check.objects if o.type.name == 'MonoBehaviour']
    if expected != {t['m_Name']: t['data'] for t in trees}:
        raise ValueError('Gjenlesing mislyktes')
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['installer','avinstaller'])
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    p = args.file
    if p.name != 'text.en_gb' or p.is_symlink() or not p.is_file():
        parser.error('Velg den vanlige fila text.en_gb')
    backup = p.with_name(p.name+'.nb.bak')
    receipt = p.with_name(p.name+'.nb.sha256')
    meta = json.loads(Path(__file__).with_name('endringer.json').read_bytes())
    current = p.read_bytes()
    if args.action == 'installer':
        if digest(current) != meta['original']:
            parser.error('Feil spillversjon eller allerede endret fil')
        result = translate(current, meta['edits'])
        if backup.exists() or receipt.exists():
            parser.error('Sikkerhetskopi eller kvittering finnes allerede')
        with backup.open('xb') as f:
            f.write(current)
        with receipt.open('x') as f:
            f.write(digest(result))
        if backup.read_bytes() != current or p.read_bytes() != current:
            parser.error('Fil endret under installasjon')
        replace(p, result)
    else:
        if backup.is_symlink() or receipt.is_symlink() or not backup.is_file() or not receipt.is_file():
            parser.error('Mangler gyldig sikkerhetskopi eller kvittering')
        original = backup.read_bytes()
        if digest(original) != meta['original'] or digest(current) != receipt.read_text():
            parser.error('Endret spillfil eller sikkerhetskopi. Avbryter.')
        replace(p, original)
        if p.read_bytes() != original:
            raise ValueError('Tilbakeføring mislyktes')
        receipt.unlink()
        backup.unlink()
    print('OK')

if __name__ == '__main__':
    main()
