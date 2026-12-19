# Como contribuir com o ACERVO

**Não sabe usar Git?** Abra uma [Issue de sugestão](../../issues/new/choose): é um formulário. Alguém transforma em artigo.

## Estrutura de um artigo
Cada artigo é uma pasta em `conteudo/<modulo>/<id>/`. O `id` é único no acervo inteiro (ex.: `agua-001`).

```
meta.yml     # dados do artigo
pt-BR.md     # texto original (obrigatório)
en.md, es.md # traduções (opcionais)
```

### `meta.yml`
```yaml
nivel: basico            # basico | intermediario | avancado
trilha: agora            # agora | semana | mes | reconstruir | antes
tipo: guia               # guia | cartao (cabe numa tela) | checklist
risco: medio             # baixo | medio | alto
emergencia: sim          # sim = entra no Modo Emergência
tags: [agua, cloro]
fontes:                  # risco medio/alto: ao menos uma fonte com url
  - nome: Ministério da Saúde — Água para consumo humano
    url: https://...
licenca: CC BY-SA 4.0    # CC BY-SA 4.0 | CC BY 4.0 | CC0 | dominio publico
versao: 1                # aumente a cada mudança de conteúdo
revisado_em: 2026-12-19  # data da última conferência com as fontes
```

### `<idioma>.md`
```yaml
---
titulo: "Água segura: fervura e cloro"   # aspas se tiver ":"
idioma: pt-BR
palavras: [beber, potável, água suja]    # como as pessoas buscariam
status: original         # original | traduzido-auto | traduzido-revisado
---
```
Traduções também levam `versao_origem: <versao do meta.yml que foi traduzida>`. Assim a auditoria mostra traduções que ficaram para trás.

Para citar outro artigo: `[texto](artigo:energia-002)`. O build recusa link para artigo inexistente.

## Molde do texto
Quem lê pode estar com medo, com pressa, no escuro e com pouca bateria.
1. **Primeira linha: o que fazer já.** Nada de introdução.
2. Passos numerados, uma ação por linha, verbo no imperativo.
3. Seção **Nunca faça** quando houver erro comum perigoso.
4. Seção **Procure ajuda se** com os sinais de gravidade e o número (SAMU 192, Bombeiros 193, Defesa Civil 199).
5. Números concretos (litros, gotas, minutos), sempre da fonte.
6. `tipo: cartao`: até 150 palavras.

## Regras
- Só conteúdo próprio ou de licença livre/domínio público, com fonte citada. Material NC (não comercial), como wikiHow e iFixit, não entra.
- Saúde, eletricidade e química: só fonte oficial e `risco` medio ou alto.
- Artigos `risco: alto` com tradução `traduzido-auto` são publicados em pt-BR até um humano revisar a tradução.
- Sem instruções que facilitem violência contra pessoas. O foco é proteção, prevenção e solução de problemas.
- Imagens: autor, fonte e licença registrados; texto alternativo por idioma.

## Testar
```
pip install -r requirements.txt
python build.py            # valida e gera out/
python scripts/auditar.py  # relatório de cobertura e pendências
```

## Revisão
A validação automática roda em todo Pull Request. Depois vem a revisão humana: precisão, segurança, licença e clareza. Artigos `risco: alto` passam por 2 revisores.
