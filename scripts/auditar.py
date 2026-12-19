"""Relatório de saúde do acervo, em Markdown. Base da revisão periódica.

Uso: python scripts/auditar.py [--meses 12]
Não falha o build: aponta o que precisa de atenção.
Metas de cobertura: docs/PRIORIDADES.md.
"""
import collections, datetime, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import build  # noqa: E402

META_AGORA = 15  # primeiros artigos da trilha "agora" (docs/PRIORIDADES.md)
MODULOS_AGORA = ['agua', 'energia', 'alimentos', 'saude', 'abrigo', 'comunicacao']


def main():
    meses = int(sys.argv[sys.argv.index('--meses') + 1]) if '--meses' in sys.argv else 12
    arts, err, _ = build.carregar()
    hoje = datetime.date.today()
    out = [f'# Auditoria do ACERVO ({hoje})', '']
    if err:
        out += [f'**{len(err)} erro(s) de validação.** Rode `python build.py`.', '']

    por_trilha = collections.Counter(a['trilha'] for a in arts)
    agora = [a for a in arts if a['trilha'] == 'agora']
    out += ['## Cobertura', f'- Artigos: **{len(arts)}**',
            f'- Trilha "agora": **{len(agora)}/{META_AGORA}**',
            '- Por trilha: ' + ', '.join(f'{k} {v}' for k, v in sorted(por_trilha.items())),
            f'- Modo Emergência: {sum(a["emergencia"] for a in arts)} artigo(s)']
    faltam = [m for m in MODULOS_AGORA if not any(a['modulo'] == m and a['trilha'] == 'agora' for a in arts)]
    if faltam:
        out.append(f'- Módulos da trilha "agora" ainda vazios: {", ".join(faltam)}')

    out += ['', '## Traduções']
    for lg in build.IDIOMAS:
        if lg == build.BASE:
            continue
        tem = [a for a in arts if lg in a['tr']]
        rev = [a for a in tem if a['tr'][lg]['status'] == 'traduzido-revisado']
        out.append(f'- {lg}: {len(tem)}/{len(arts)} traduzidos, {len(rev)} revisados por humano')
    desatual = [f'{a["id"]}/{lg}' for a in arts for lg, t in a['tr'].items()
                if lg != build.BASE and t.get('versao_origem') not in (None, a['versao'])]
    if desatual:
        out.append(f'- Traduções de versão antiga: {", ".join(desatual)}')

    out += ['', '## Atenção']
    limite = hoje - datetime.timedelta(days=30 * meses)
    velhos = [a['id'] for a in arts if a['revisado_em'] and datetime.date.fromisoformat(a['revisado_em']) < limite]
    itens = []
    if velhos:
        itens.append(f'- Sem revisão há mais de {meses} meses: {", ".join(velhos)}')
    alto = [a['id'] for a in arts if a['risco'] == 'alto'
            and any(t['status'] == 'traduzido-auto' for t in a['tr'].values())]
    if alto:
        itens.append(f'- Risco alto com tradução automática (sai em pt-BR até revisar): {", ".join(alto)}')
    sem_url = [a['id'] for a in arts if not any(f['url'] for f in a['fontes'])]
    if sem_url:
        itens.append(f'- Sem nenhuma fonte com link: {", ".join(sem_url)}')
    longos = [a['id'] for a in arts if a['tipo'] == 'cartao' and len(a['tr'][build.BASE]['corpo'].split()) > 150]
    if longos:
        itens.append(f'- Cartões com mais de 150 palavras (devem caber numa tela): {", ".join(longos)}')
    out += itens or ['- Nada pendente.']
    print('\n'.join(out))


if __name__ == '__main__':
    main()
