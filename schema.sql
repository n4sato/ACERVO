-- Formato do pacote ACERVO. Um arquivo por idioma: acervo.<idioma>.db
-- Cada pacote tem TODOS os artigos. Se não houver tradução publicável,
-- o texto vem em pt-BR e traducoes.idioma = 'pt-BR' (o app mostra o aviso).
-- Mudou o formato? Aumente FORMATO em build.py e registre em docs/.

CREATE TABLE info(chave TEXT PRIMARY KEY, valor TEXT);  -- formato, idioma, artigos

CREATE TABLE artigos(
  id TEXT PRIMARY KEY,
  modulo TEXT NOT NULL,
  nivel TEXT NOT NULL,        -- basico | intermediario | avancado
  trilha TEXT NOT NULL,       -- agora | semana | mes | reconstruir | antes
  tipo TEXT NOT NULL,         -- guia | cartao | checklist
  risco TEXT NOT NULL,        -- baixo | medio | alto
  emergencia INTEGER NOT NULL,-- 1 = entra no Modo Emergência
  licenca TEXT NOT NULL,
  versao INTEGER NOT NULL,
  revisado_em TEXT NOT NULL   -- AAAA-MM-DD
);

CREATE TABLE fontes(artigo_id TEXT NOT NULL, nome TEXT NOT NULL, url TEXT);

CREATE TABLE traducoes(
  artigo_id TEXT PRIMARY KEY,
  idioma TEXT NOT NULL,       -- idioma real do texto (pode ser pt-BR no pacote en/es)
  titulo TEXT NOT NULL,
  corpo_md TEXT NOT NULL,
  status TEXT NOT NULL        -- original | traduzido-auto | traduzido-revisado
);

CREATE TABLE tags(artigo_id TEXT NOT NULL, tag TEXT NOT NULL);

-- Busca: remove acentos; o app deve buscar por prefixo ("carreg*").
-- Ordenar com bm25(busca, 10, 5, 1, 2): título e palavras pesam mais.
CREATE VIRTUAL TABLE busca USING fts5(
  titulo, palavras, corpo, tags, artigo_id UNINDEXED,
  tokenize = 'unicode61 remove_diacritics 2'
);
