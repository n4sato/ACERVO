# ACERVO

Enciclopédia **offline** e **gratuita** de manuais práticos: sobrevivência, resolução de problemas físicos, técnicos e de software, autossuficiência, saúde básica, segurança e organização coletiva em crises.

- **100% offline** depois de instalado. A internet serve só para atualizar o app e o conteúdo.
- **Leve**: textos em Markdown, distribuídos em um pacote SQLite por idioma, com busca. Todo o texto vai dentro do app.
- **Multilíngue** (pt-BR, en, es) e com fotos e diagramas em pacotes separados.
- **Aberto**: qualquer pessoa pode sugerir conteúdo, que é revisado antes de entrar.
- Três níveis: básico, intermediário e avançado.

## Status
Em desenvolvimento inicial (v0.4.1). Veja [docs/HANDOFF.md](docs/HANDOFF.md).

## Testar o build
```
pip install -r requirements.txt
python build.py            # valida conteudo/ e gera out/acervo.<idioma>.db + manifest.json
python scripts/auditar.py  # cobertura, traduções e pendências
```
Revisão mensal de eficácia: [docs/REVISAO-PERIODICA.md](docs/REVISAO-PERIODICA.md).

## Como contribuir
Leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## Licenças
- Código: [MIT](LICENSE)
- Conteúdo (manuais e artigos): [CC BY-SA 4.0](CONTENT-LICENSE.md)

## Aviso
O conteúdo é educativo e não substitui profissionais de saúde, segurança ou serviços de emergência.
