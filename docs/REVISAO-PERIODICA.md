# Revisão periódica: o ACERVO está funcionando?

Rodar **a cada mês** (ou a cada 10 artigos novos). Registrar o resultado no fim deste arquivo, em poucas linhas. O objetivo é separar o que funciona na prática do que só parecia bom no papel.

## 1. Números (5 minutos)
```
python build.py && python scripts/auditar.py
```
Anotar: total de artigos, trilha "agora" (meta: 15), traduções revisadas, pendências.

## 2. Perguntas que decidem
Responder com fato, não com intenção. "Não sei" é resposta válida e vira tarefa.

**Conteúdo**
- A trilha "agora" avançou desde a última revisão? Se não, o que travou?
- Algum artigo foi testado por alguém de fora, de verdade (ler e seguir os passos)? O que confundiu?
- Alguma fonte oficial mudou de orientação? (`revisado_em` com mais de 12 meses aparece na auditoria.)

**Uso real** (o app não coleta dados; estes são os únicos sinais)
- Issues e sugestões novas de pessoas de fora do projeto.
- Downloads dos Releases (`gh api repos/n4sato/ACERVO/releases --jq '.[].assets[].download_count'`), quando houver.
- Alguém conseguiu instalar e usar sem internet num celular barato ou antigo?

**Técnico**
- Os pacotes continuam pequenos? (Meta: texto de todos os módulos < 5 MB por idioma; APK base < 30 MB.)
- Alguma decisão no papel ainda não foi testada em aparelho real? Listar e marcar teste.
- Dependências novas se justificam? Cada uma é algo a manter por anos.

**Sustentabilidade**
- Quantas pessoas além do autor contribuíram? Projeto de uma pessoa só é o maior risco a longo prazo.
- Se o autor sumir por 6 meses, alguém consegue continuar só lendo o repositório?

## 3. Decidir
Cada revisão termina com no máximo **3 ações** para o mês seguinte. Algo que aparece em 3 revisões seguidas sem avançar: cortar ou mudar a abordagem.

## Hipóteses a confirmar ou derrubar
| Hipótese | Como testar | Status |
|---|---|---|
| Texto embutido no APK basta para quem já está sem internet | Instalar e usar em modo avião, celular de entrada | A testar (v0.5) |
| Busca por prefixo + palavras-chave encontra o artigo certo | 10 pessoas buscam 5 situações com as próprias palavras | A testar |
| FTS5 funciona no app | Rodar `@sqlite.org/sqlite-wasm` no WebView do Android 7 ou superior | A testar (o `sql.js` padrão NÃO tem FTS5: verificado em 19/12/2026) |
| Tradução automática + revisão humana dá conta de en/es | Contar traduções revisadas por mês | A medir |
| Contribuidores vêm pelo formulário de Issue | Contar Issues de pessoas de fora | A medir |

## Registro
| Data | Artigos (agora/15) | Destaques | Ações |
|---|---|---|---|
| 2026-12-19 | 2 (2/15) | Build reescrito (YAML real, validação, 1 pacote por idioma, manifest com sha256); fontes oficiais nos 2 artigos; CI; formulário de Issue | 1) Escrever os 13 artigos que faltam na trilha "agora", começando por água e saúde. 2) Spike do app com sqlite-wasm. 3) Achar 1 revisor de saúde. |
