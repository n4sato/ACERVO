# Biblioteca do ACERVO: catálogo de obras

**Regra:** só entra obra com licença verificada (domínio público, licença aberta compatível ou autorização por escrito). Cada obra mantém a própria licença e **não** é relicenciada como CC BY-SA. Texto bíblico não pode ser alterado.

Status: **catálogo de planejamento**. Nenhum texto foi importado ainda.

## Bíblias que podem ser incluídas

| Prioridade | Obra | Idioma | Católica? | Licença | Fonte para importar |
|---|---|---|---|---|---|
| 1 | Bíblia Sagrada, Pe. Antônio Pereira de Figueiredo (1790) | pt | Sim, com deuterocanônicos | Domínio público (obra de 1790) | A localizar texto digital confiável e completo (conferir se inclui os deuterocanônicos) |
| 1 | World English Bible, edição Católica (WEB-C) | en | Sim, ordem e livros católicos | Domínio público (o nome "World English Bible" é marca da eBible.org) | eBible.org, id `eng-web-c` (USFM) |
| 2 | Douay-Rheims 1899 (Challoner) | en | Sim, traduzida da Vulgata | Domínio público | eBible.org, id `engDRA` |
| 2 | Torres Amat ou Scío de San Miguel | es | Sim, traduzidas da Vulgata | Domínio público (séculos XVIII e XIX) | A localizar texto digital |
| 2 | João Ferreira de Almeida (versão antiga) | pt | Não (protestante, sem deuterocanônicos) | Domínio público | open-bibles `por-almeida` ou Project Gutenberg nº 62383 |
| 2 | Reina-Valera 1909 | es | Não (protestante) | Domínio público | open-bibles `spa-rv1909` |
| 3 | Vulgata Clementina | la | Sim | Domínio público | open-bibles `lat-clementine` |
| 3 | Bíblia Livre Para Todos (BLT) | pt | Verificar o cânon | Licença aberta; conferir os termos exatos | eBible.org, id `porblt` |
| 3 | Versión Biblia Libre (VBL) | es | Verificar o cânon | CC BY-SA 4.0 | open-bibles `spa-vbl` |

Repositório de apoio com várias dessas obras em formatos USFX/OSIS: `seven1m/open-bibles` (conferir a licença de cada arquivo antes de usar).

## Não podem ser incluídas sem autorização (direitos autorais)
Bíblia Ave-Maria, Bíblia de Jerusalém, Bíblia Pastoral, tradução da CNBB, NVI, NTLH, NAA, ARA e edições modernas de Almeida, NABRE, RSV-CE, ESV, NIV e similares. Caminho possível: pedir autorização às editoras para uso offline em app gratuito. Confirmar a situação de cada uma com a editora.

## Outros documentos propostos

| Documento | Licença / situação | Observação |
|---|---|---|
| Constituição Federal de 1988 e leis de interesse prático (CDC, Código Civil...) | Leis não têm proteção autoral no Brasil (Lei 9.610, art. 8º) | Usar o texto oficial (planalto.gov.br) |
| Declaração Universal dos Direitos Humanos (ONU, em português) | Verificar os termos de uso da ONU | Reproduzir sem alterações |
| Manuais de campo do Exército dos EUA (ex.: FM 21-76 Sobrevivência, FM 4-25.11 Primeiros Socorros) | Obras do governo dos EUA, em domínio público | Conferir edição e restrições de distribuição; traduzir e revisar |
| Orações tradicionais (Pai-Nosso, Ave-Maria, Salve-Rainha, Credo) | Textos tradicionais; versões litúrgicas atuais podem ter direitos | Conferir a versão usada |
| Wikipédia, Wikibooks, Wikiversidade (pt, en, es) | CC BY-SA, exige atribuição | Possível via formato ZIM (Kiwix) |
| OMS, Cruz Vermelha, Hesperian Health Guides | Licenças variam; várias são não comerciais (NC) | NC não se mistura com o conteúdo CC BY-SA: tratar como obra separada ou pedir autorização |
| Manuais da Defesa Civil e de órgãos oficiais (gov.br) | Verificar cada publicação | Registrar a licença na ficha da obra |

## Formato e importação (a implementar)
```
biblioteca/<obra>/obra.yml   # nome, idioma, canon, licenca, fonte, data_download, hash
```
O texto não precisa ser versionado no Git: um script (`scripts/importar_biblia.py`, a criar em um ambiente com internet) baixa a fonte, confere o hash e gera o pacote.

Pacote por obra (`biblioteca.<obra>.db`):
```sql
CREATE TABLE livros(id INTEGER PRIMARY KEY, abrev TEXT, nome TEXT, testamento TEXT, ordem INTEGER);
CREATE TABLE versiculos(livro_id INTEGER, cap INTEGER, ver INTEGER, texto TEXT, PRIMARY KEY(livro_id, cap, ver));
CREATE VIRTUAL TABLE busca_biblia USING fts5(texto, livro_id UNINDEXED, cap UNINDEXED, ver UNINDEXED);
```
Estimativa: cerca de 4 a 5 MB de texto por tradução, bem menos compactado. Fica fora do APK base, baixado sob demanda.
