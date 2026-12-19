"""Valida conteudo/ e gera os pacotes do app.

Saída em out/:
  acervo.<idioma>.db   um pacote SQLite por idioma, com todos os artigos
  manifest.json        formato, tamanho e sha256 de cada pacote
  data.json            os mesmos dados em JSON (protótipo web)

Uso: python build.py            valida e gera
     python build.py --validar  só valida
"""
import datetime, hashlib, json, pathlib, re, sqlite3, sys

import yaml

FORMATO = 2  # versão do formato do pacote (schema.sql)
IDIOMAS = ['pt-BR', 'en', 'es']
BASE = 'pt-BR'
ENUMS = {
    'nivel': {'basico', 'intermediario', 'avancado'},
    'trilha': {'agora', 'semana', 'mes', 'reconstruir', 'antes'},
    'tipo': {'guia', 'cartao', 'checklist'},
    'risco': {'baixo', 'medio', 'alto'},
}
STATUS = {'original', 'traduzido-auto', 'traduzido-revisado'}
OBRIGATORIOS = ['nivel', 'trilha', 'tipo', 'risco', 'emergencia', 'fontes', 'licenca', 'versao', 'revisado_em']
LICENCAS = {'CC BY-SA 4.0', 'CC BY 4.0', 'CC0', 'dominio publico'}
LINK = re.compile(r'\]\(artigo:([a-z0-9-]+)\)')

R = pathlib.Path(__file__).parent
C, O = R / 'conteudo', R / 'out'


def ler_md(p, err):
    m = re.match(r'---\n(.*?)\n---\n(.*)', p.read_text(encoding='utf-8'), re.S)
    if not m:
        err.append(f'{p}: sem frontmatter (--- ... ---)')
        return None, ''
    try:
        return yaml.safe_load(m.group(1)) or {}, m.group(2).strip()
    except yaml.YAMLError as e:
        err.append(f'{p}: frontmatter inválido (título com ":" precisa de aspas): {e}')
        return None, ''


def lista(v):
    if v is None:
        return []
    if isinstance(v, str):
        return [x.strip() for x in v.split(',') if x.strip()]
    return [str(x).strip() for x in v]


def carregar():
    """Lê e valida todo o conteúdo. Devolve (artigos, erros, avisos)."""
    arts, err, avisos, ids = [], [], [], set()
    for d in sorted(x for x in C.glob('*/*') if x.is_dir()):
        nome = f'{d.parent.name}/{d.name}'
        if d.name in ids:
            err.append(f'{nome}: id repetido em outro módulo')
        ids.add(d.name)
        mp = d / 'meta.yml'
        if not mp.exists():
            err.append(f'{nome}: falta meta.yml'); continue
        try:
            meta = yaml.safe_load(mp.read_text(encoding='utf-8')) or {}
        except yaml.YAMLError as e:
            err.append(f'{nome}/meta.yml inválido: {e}'); continue

        for k in OBRIGATORIOS:
            if meta.get(k) in (None, '', []):
                err.append(f'{nome}: falta "{k}" no meta.yml')
        for k, ok in ENUMS.items():
            if k in meta and meta[k] not in ok:
                err.append(f'{nome}: {k}="{meta[k]}" inválido; use {sorted(ok)}')
        if meta.get('licenca') and meta['licenca'] not in LICENCAS:
            err.append(f'{nome}: licenca "{meta["licenca"]}" não aceita; use {sorted(LICENCAS)}')
        emerg = meta.get('emergencia')
        if emerg not in ('sim', 'nao', None):
            err.append(f'{nome}: emergencia deve ser sim ou nao')
        if not isinstance(meta.get('versao', 1), int):
            err.append(f'{nome}: versao deve ser um número inteiro')
        rev = meta.get('revisado_em')
        if rev is not None and not isinstance(rev, datetime.date):
            err.append(f'{nome}: revisado_em deve ser AAAA-MM-DD')

        fontes = []
        for f in meta.get('fontes') or []:
            if isinstance(f, str):
                f = {'nome': f}
            if not isinstance(f, dict) or not f.get('nome'):
                err.append(f'{nome}: cada fonte precisa de "nome" (e "url", se houver)'); continue
            fontes.append({'nome': str(f['nome']), 'url': f.get('url')})
        oficial = any(f['url'] for f in fontes)
        if meta.get('risco') in ('medio', 'alto') and not oficial:
            err.append(f'{nome}: risco {meta["risco"]} exige ao menos uma fonte com url')

        if not (d / f'{BASE}.md').exists():
            err.append(f'{nome}: falta {BASE}.md')
        tr = {}
        for f in sorted(d.glob('*.md')):
            if f.stem not in IDIOMAS:
                err.append(f'{nome}/{f.name}: idioma desconhecido; use {IDIOMAS}'); continue
            fm, corpo = ler_md(f, err)
            if fm is None:
                continue
            st = fm.get('status', 'original')
            if not fm.get('titulo'):
                err.append(f'{nome}/{f.name}: sem titulo')
            if fm.get('idioma') != f.stem:
                err.append(f'{nome}/{f.name}: idioma "{fm.get("idioma")}" não bate com o nome do arquivo')
            if st not in STATUS:
                err.append(f'{nome}/{f.name}: status "{st}" inválido; use {sorted(STATUS)}')
            if f.stem == BASE and st != 'original':
                err.append(f'{nome}/{f.name}: o texto em {BASE} deve ter status original')
            if not corpo:
                err.append(f'{nome}/{f.name}: texto vazio')
            tr[f.stem] = {'titulo': fm.get('titulo', ''), 'corpo': corpo, 'status': st,
                          'palavras': lista(fm.get('palavras')), 'versao_origem': fm.get('versao_origem')}
        arts.append({'id': d.name, 'modulo': d.parent.name, 'nivel': meta.get('nivel'),
                     'trilha': meta.get('trilha'), 'tipo': meta.get('tipo'), 'risco': meta.get('risco'),
                     'emergencia': emerg == 'sim', 'licenca': meta.get('licenca'),
                     'versao': meta.get('versao'), 'revisado_em': str(rev) if rev else None,
                     'tags': lista(meta.get('tags')), 'fontes': fontes, 'tr': tr})

    for a in arts:
        for lg, t in a['tr'].items():
            for alvo in LINK.findall(t['corpo']):
                if alvo not in ids:
                    err.append(f'{a["id"]}/{lg}.md: link para artigo inexistente "{alvo}"')
    return arts, err, avisos


def texto_para(a, lang, avisos):
    """Texto publicável no idioma pedido, ou o original em pt-BR."""
    t = a['tr'].get(lang)
    if t and a['risco'] == 'alto' and t['status'] == 'traduzido-auto':
        avisos.append(f'{a["id"]}/{lang}: risco alto sem revisão humana; publicado em {BASE}')
        t = None
    if t:
        return lang, t
    return BASE, a['tr'][BASE]


def gerar(arts, avisos):
    O.mkdir(exist_ok=True)
    for velho in O.glob('*.db'):
        velho.unlink()
    schema = (R / 'schema.sql').read_text(encoding='utf-8')
    pacotes = []
    for lang in IDIOMAS:
        db = O / f'acervo.{lang}.db'
        db.unlink(missing_ok=True)
        c = sqlite3.connect(db)
        c.executescript(schema)
        traduzidos = 0
        for a in arts:
            real, t = texto_para(a, lang, avisos)
            traduzidos += real == lang
            c.execute('insert into artigos values(?,?,?,?,?,?,?,?,?,?)',
                      (a['id'], a['modulo'], a['nivel'], a['trilha'], a['tipo'], a['risco'],
                       int(a['emergencia']), a['licenca'], a['versao'], a['revisado_em']))
            c.executemany('insert into fontes values(?,?,?)', [(a['id'], f['nome'], f['url']) for f in a['fontes']])
            c.execute('insert into traducoes values(?,?,?,?,?)', (a['id'], real, t['titulo'], t['corpo'], t['status']))
            c.executemany('insert into tags values(?,?)', [(a['id'], g) for g in a['tags']])
            c.execute('insert into busca values(?,?,?,?,?)',
                      (t['titulo'], ' '.join(t['palavras']), t['corpo'], ' '.join(a['tags']), a['id']))
        c.executemany('insert into info values(?,?)',
                      [('formato', str(FORMATO)), ('idioma', lang), ('artigos', str(len(arts)))])
        c.commit(); c.execute('vacuum'); c.close()
        dados = db.read_bytes()
        pacotes.append({'arquivo': db.name, 'idioma': lang, 'artigos': len(arts), 'traduzidos': traduzidos,
                        'bytes': len(dados), 'sha256': hashlib.sha256(dados).hexdigest()})
        print(f'{db.name}: {len(dados)} bytes, {traduzidos}/{len(arts)} no idioma')
    (O / 'manifest.json').write_text(json.dumps({'formato': FORMATO, 'pacotes': pacotes}, ensure_ascii=False, indent=1),
                                     encoding='utf-8')
    (O / 'data.json').write_text(json.dumps({'formato': FORMATO, 'articles': arts}, ensure_ascii=False), encoding='utf-8')


def main():
    arts, err, avisos = carregar()
    if err:
        print('ERROS:\n- ' + '\n- '.join(err)); sys.exit(1)
    if '--validar' not in sys.argv:
        gerar(arts, avisos)
    for a in avisos:
        print('AVISO:', a)
    print(f'OK: {len(arts)} artigos')


if __name__ == '__main__':
    main()
