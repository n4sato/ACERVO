"""Valida conteudo/ e gera pacotes SQLite (modulo.idioma.db) e out/data.json."""
import sqlite3, json, pathlib, sys, re
R = pathlib.Path(__file__).parent; C = R / 'conteudo'; O = R / 'out'; O.mkdir(exist_ok=True)
REQ = ['nivel', 'risco', 'fonte', 'licenca', 'versao']

def kv(txt):
    d = {}
    for l in txt.splitlines():
        if ':' in l and not l.startswith('#'):
            k, v = l.split(':', 1); d[k.strip()] = v.strip().strip('"')
    return d

def md(p):
    m = re.match(r'---\n(.*?)\n---\n(.*)', p.read_text(encoding='utf-8'), re.S)
    if not m: raise SystemExit(f'{p}: sem frontmatter')
    return kv(m.group(1)), m.group(2).strip()

arts, err = [], []
for d in sorted(x for x in C.glob('*/*') if x.is_dir()):
    meta = kv((d / 'meta.yml').read_text(encoding='utf-8'))
    miss = [k for k in REQ if k not in meta]
    if miss: err.append(f'{d.name}: faltam {miss}')
    if not (d / 'pt-BR.md').exists(): err.append(f'{d.name}: falta pt-BR.md')
    tr = {}
    for f in sorted(d.glob('*.md')):
        fm, body = md(f)
        st = fm.get('status', 'original')
        tr[f.stem] = {'titulo': fm.get('titulo', ''), 'corpo': body, 'status': st}
        if not fm.get('titulo'): err.append(f'{d.name}/{f.name}: sem titulo')
        if meta.get('risco') == 'alto' and st == 'traduzido-auto':
            err.append(f'{d.name}/{f.name}: risco alto exige revisão humana')
    tags = [t.strip() for t in meta.get('tags', '').split(',') if t.strip()]
    arts.append({**meta, 'id': d.name, 'modulo': d.parent.name, 'tags': tags, 'tr': tr})
if err:
    print('ERROS:\n' + '\n'.join(err)); sys.exit(1)

S = (R / 'schema.sql').read_text()
langs = sorted({l for a in arts for l in a['tr']})
for mod in sorted({a['modulo'] for a in arts}):
    for lang in langs:
        db = O / f'{mod}.{lang}.db'; db.unlink(missing_ok=True)
        c = sqlite3.connect(db); c.executescript(S)
        for a in arts:
            if a['modulo'] != mod or lang not in a['tr']: continue
            t = a['tr'][lang]
            c.execute('insert into artigos values(?,?,?,?,?)', (a['id'], mod, a['nivel'], a['risco'], int(a['versao'])))
            c.execute('insert into traducoes values(?,?,?,?,?)', (a['id'], lang, t['titulo'], t['corpo'], t['status']))
            c.execute('insert into busca values(?,?,?,?,?)', (t['titulo'], t['corpo'], ' '.join(a['tags']), lang, a['id']))
            for g in a['tags']: c.execute('insert into tags values(?,?)', (a['id'], g))
        c.commit(); c.close(); print(f'{db.name}: {db.stat().st_size} bytes')
(O / 'data.json').write_text(json.dumps({'articles': arts}, ensure_ascii=False), encoding='utf-8')
print(f'OK: {len(arts)} artigos, idiomas {langs}')
