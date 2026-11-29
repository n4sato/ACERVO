# Como contribuir com o ACERVO

## Enviar um artigo
Cada artigo é uma pasta em `conteudo/<modulo>/<id>/`:

```
meta.yml     # dados do artigo
pt-BR.md     # texto original (obrigatório)
en.md, es.md # traduções (opcionais)
```

`meta.yml`:
```yaml
nivel: basico            # basico | intermediario | avancado
tags: energia, celular
risco: baixo             # baixo | medio | alto
fonte: autoria propria   # ou link da fonte
licenca: CC BY-SA 4.0    # ou dominio publico
versao: 1
emergencia: nao          # sim para o Modo Emergência
```

Cada `<idioma>.md` começa com:
```yaml
---
titulo: Título do artigo
idioma: pt-BR
status: original         # original | traduzido-auto | traduzido-revisado
---
```

Abra um Pull Request. Não sabe usar? Abra uma Issue com o texto.

## Regras
- Só conteúdo próprio ou de licença livre/domínio público, com fonte citada.
- Saúde, eletricidade e química: apenas fontes oficiais, com aviso de segurança.
- Artigos de `risco: alto` só saem em outro idioma depois de revisão humana.
- Sem instruções que facilitem violência contra pessoas. O foco é proteção, prevenção e solução de problemas.
- Imagens: autor, fonte e licença registrados; texto alternativo por idioma.
- Textos claros, curtos e práticos.

## Revisão
Validação automática (`python build.py`), depois revisão humana. Artigos de risco alto passam por 2 revisores.
