-- Tabelas que vão dentro de cada pacote (módulo + idioma)
CREATE TABLE artigos(id TEXT PRIMARY KEY, modulo TEXT, nivel TEXT, risco TEXT, versao INTEGER);
CREATE TABLE traducoes(artigo_id TEXT, idioma TEXT, titulo TEXT, corpo_md TEXT, status TEXT, PRIMARY KEY(artigo_id, idioma));
CREATE TABLE tags(artigo_id TEXT, tag TEXT);
CREATE VIRTUAL TABLE busca USING fts5(titulo, corpo, tags, idioma UNINDEXED, artigo_id UNINDEXED);
